"""Test infrastructure that already works: a scripted `JudgeClient`, rule-based pointwise and
pairwise judges, a `NoisyJudgeClient` that errs at known rates (so TPR/TNR are predictable), and
a seeded synthetic label set. No network."""

from __future__ import annotations

import hashlib
import json
import random
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path
from typing import Any, Literal

import pytest

from calibrated_judge.client import JudgeCompletion
from calibrated_judge.models import LabeledExample

TODO = "not written yet"


def completion(text: str, model: str = "fake-judge-1") -> JudgeCompletion:
    return JudgeCompletion(
        text=text, model=model, input_tokens=100, output_tokens=20, latency_ms=5.0
    )


def verdict_json(passed: bool, critique: str = "reason") -> str:
    return json.dumps({"critique": critique, "pass": passed})


Winner = Literal["first", "second", "tie"]


def pair_verdict_json(winner: Winner, critique: str = "reason") -> str:
    return json.dumps({"critique": critique, "winner": winner})


class ScriptedJudgeClient:
    """Replays `replies` in order (a reply may be an exception to raise). Records every call."""

    def __init__(self, replies: Sequence[str | Exception]) -> None:
        self.replies = list(replies)
        self.calls: list[dict[str, str]] = []
        self.schemas: list[Mapping[str, Any]] = []

    def complete(
        self, *, system: str, user: str, model: str, output_schema: Mapping[str, Any]
    ) -> JudgeCompletion:
        self.calls.append({"system": system, "user": user, "model": model})
        self.schemas.append(output_schema)
        if not self.replies:
            raise AssertionError("ScriptedJudgeClient ran out of replies")
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return completion(reply, model)


class RuleJudgeClient:
    """Deterministic pointwise judge: `rule(user_message) -> bool` decides the verdict. Lets
    tests build length-biased judges without any model. The rule sees the whole rendered user
    message, few-shot examples included: use a prompt without few-shot, or make the rule look
    only at the graded part."""

    def __init__(self, rule: Callable[[str], bool]) -> None:
        self.rule = rule

    def complete(
        self, *, system: str, user: str, model: str, output_schema: Mapping[str, Any]
    ) -> JudgeCompletion:
        return completion(verdict_json(self.rule(user)), model)


class PairRuleJudgeClient:
    """Deterministic pairwise judge: `rule(user_message) -> "first" | "second" | "tie"`.
    `PairRuleJudgeClient(lambda user: "first")` is a fully position-biased judge."""

    def __init__(self, rule: Callable[[str], Winner]) -> None:
        self.rule = rule

    def complete(
        self, *, system: str, user: str, model: str, output_schema: Mapping[str, Any]
    ) -> JudgeCompletion:
        return completion(pair_verdict_json(self.rule(user)), model)


class NoisyJudgeClient:
    """Reads the truth from the `[BAD]` marker of the LAST line of the user message (the graded
    output) and flips it at known rates: a good output fails with probability `fnr`, a bad one
    passes with probability `fpr`. The flip is a hash of the message plus `seed`, so the same
    message always gets the same verdict (retries and reruns agree)."""

    def __init__(self, fnr: float, fpr: float, seed: int = 0) -> None:
        self.fnr = fnr
        self.fpr = fpr
        self.seed = seed

    def complete(
        self, *, system: str, user: str, model: str, output_schema: Mapping[str, Any]
    ) -> JudgeCompletion:
        last_line = user.rstrip().splitlines()[-1] if user.strip() else ""
        good = "[BAD]" not in last_line
        digest = hashlib.sha256(f"{self.seed}:{user}".encode()).digest()
        u = int.from_bytes(digest[:8], "big") / 2**64
        passed = (u >= self.fnr) if good else (u < self.fpr)
        return completion(verdict_json(passed), model)


def make_labels(n: int = 160, pass_rate: float = 0.5, seed: int = 0) -> list[LabeledExample]:
    """Synthetic labelled outputs. The text of a failing output contains the marker `[BAD]`, so a
    rule-based fake judge can read the 'truth' from the prompt."""
    rng = random.Random(seed)
    out: list[LabeledExample] = []
    for i in range(n):
        good = rng.random() < pass_rate
        out.append(
            LabeledExample(
                id=f"ex{i:03d}",
                input=f"customer question {i}",
                output=f"reply {i}" if good else f"reply {i} [BAD]",
                human_pass=good,
                human_note="ok" if good else "promises a refund the policy does not allow",
            )
        )
    return out


@pytest.fixture
def labels() -> list[LabeledExample]:
    return make_labels()


@pytest.fixture
def labels_file(tmp_path: Path, labels: list[LabeledExample]) -> Path:
    path = tmp_path / "labels.jsonl"
    path.write_text("\n".join(e.model_dump_json() for e in labels) + "\n")
    return path
