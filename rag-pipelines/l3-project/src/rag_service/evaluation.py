"""Eval set and report: correctness, faithfulness, correct-refusal rate."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Literal, Protocol

from anthropic import AsyncAnthropic

from rag_service.config import DEFAULT_JUDGE_MODEL
from rag_service.models import Answer, Principal


@dataclass(frozen=True, slots=True)
class EvalCase:
    question: str
    answerable: bool
    expected_doc_ids: tuple[str, ...]
    reference_answer: str | None


@dataclass(frozen=True, slots=True)
class Judgement:
    correct: bool | None  # None for unanswerable questions
    faithful: bool | None  # None for refusals (no answer to check)
    reason: str


class Judge(Protocol):
    """LLM judge in production, scripted in tests. Correctness is judged against
    `case.reference_answer`, faithfulness against the chunks in `answer.context`."""

    async def judge(self, case: EvalCase, answer: Answer) -> Judgement: ...


class AnthropicJudge:
    """`Judge` over the Messages API (`live` runs only). Use structured output
    (`client.messages.parse(..., output_format=<a pydantic verdict model>)`), not a forced tool.
    Unanswerable cases: `correct=None`; refusals: `faithful=None` without a model call.
    `model` defaults to `DEFAULT_JUDGE_MODEL` (the same constant as `Settings.judge_model`,
    `claude-haiku-5-5`: judging is a bulk role, one call per eval question). Same request rules as
    `AnthropicGenerator`: no sampling params, thinking is adaptive and counts toward
    `max_tokens`, depth via `effort`."""

    def __init__(
        self,
        client: AsyncAnthropic,
        *,
        model: str = DEFAULT_JUDGE_MODEL,
        max_tokens: int = 16000,
        effort: Literal["low", "medium", "high", "xhigh", "max"] = "medium",
    ) -> None:
        raise NotImplementedError

    async def judge(self, case: EvalCase, answer: Answer) -> Judgement:
        raise NotImplementedError


@dataclass(frozen=True, slots=True)
class EvalReport:
    total: int
    correctness: float  # over answerable cases
    faithfulness: float  # over cases that were answered
    correct_refusal_rate: float  # over unanswerable cases
    worst: tuple[str, ...]  # questions to read by hand


def load_cases(path: Path) -> list[EvalCase]:
    """Read JSONL (see `eval/questions.jsonl`). A malformed line -> `ValueError` naming the line."""
    raise NotImplementedError


def summarise(cases: Sequence[EvalCase], judgements: Sequence[Judgement]) -> EvalReport:
    """Pure aggregation; metrics with an empty denominator are `nan`, not 0."""
    raise NotImplementedError


class AnswerFn(Protocol):
    async def __call__(self, question: str, principal: Principal) -> Answer: ...


async def run_eval(
    cases: Sequence[EvalCase],
    answer: AnswerFn,
    judge: Judge,
    principal: Principal,
) -> EvalReport:
    """Ask every case, judge it, aggregate. Needs 50+ cases with 10+ unanswerable for the real
    run (assert that in the CLI, not here)."""
    raise NotImplementedError
