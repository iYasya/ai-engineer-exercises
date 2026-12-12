"""Test infrastructure that already works: a scripted `LLMClient`, a rule-based fake judge, a
fake downstream task and seeded example/config builders. No network, no model."""

from __future__ import annotations

import json
from collections.abc import Callable, Sequence
from datetime import UTC, datetime

import pytest

from support_synth.client import Completion
from support_synth.config import GenerationConfig, PromptVersions
from support_synth.models import Dimensions, Example, Provenance

TODO = "not written yet"


def completion(text: str, model: str = "fake-model-1") -> Completion:
    return Completion(text=text, model=model, input_tokens=100, output_tokens=20)


def qa_json(question: str, answer: str) -> str:
    return json.dumps({"question": question, "answer": answer})


def verdict_json(passed: bool, critique: str = "reason") -> str:
    return json.dumps({"critique": critique, "pass": passed})


class ScriptedClient:
    """Replays `replies` in order (a reply may be an exception to raise). Records every call."""

    def __init__(self, replies: Sequence[str | Exception]) -> None:
        self.replies = list(replies)
        self.calls: list[dict[str, object]] = []

    def complete(self, *, system: str, user: str, model: str) -> Completion:
        self.calls.append({"system": system, "user": user, "model": model})
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return completion(reply, model)


class RuleClient:
    """Deterministic judge: `rule(user_message) -> bool` decides the verdict."""

    def __init__(self, rule: Callable[[str], bool]) -> None:
        self.rule = rule

    def complete(self, *, system: str, user: str, model: str) -> Completion:
        return completion(verdict_json(self.rule(user)), model)


class FakeDownstream:
    """A downstream task whose score is `base + gain_per_example * n_synthetic` plus a small
    seeded wobble, so the comparison has a known true effect."""

    def __init__(self, base: float = 0.5, gain_per_example: float = 0.0) -> None:
        self.base = base
        self.gain = gain_per_example

    def score(self, train: Sequence[Example], seed: int) -> float:
        n_synth = sum(1 for e in train if e.provenance.generator_model != "human")
        return self.base + self.gain * n_synth + ((seed * 7919) % 100) / 100_000


@pytest.fixture
def config() -> GenerationConfig:
    return GenerationConfig(
        version="test",
        personas=("new customer", "angry customer"),
        categories=("REFUND", "ACCOUNT", "SHIPPING"),
        prompts=PromptVersions(generator="gen-v1", judge="judge-v1"),
        target_size=12,
        seed=7,
    )


def make_example(
    i: int, question: str | None = None, *, model: str = "fake-model-1", config_hash: str = "h0"
) -> Example:
    q = question or f"How do I get help with problem number {i}?"
    return Example(
        id=f"ex{i}",
        question=q,
        category="REFUND",
        answer=f"Answer {i}",
        provenance=Provenance(
            config_hash=config_hash,
            generator_model=model,
            prompt_version="gen-v1",
            seed=i,
            dimensions=Dimensions(persona="new customer", category="REFUND", complexity="simple"),
            created_at=datetime(2026, 1, 1, tzinfo=UTC),
        ),
    )


@pytest.fixture
def examples() -> list[Example]:
    return [make_example(i) for i in range(20)]
