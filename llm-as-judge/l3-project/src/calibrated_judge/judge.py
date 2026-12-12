"""The judge: prompt, structured verdict, pointwise and pairwise grading."""

from __future__ import annotations

from dataclasses import dataclass

from calibrated_judge.client import JudgeClient
from calibrated_judge.models import Grade, LabeledExample, PairGrade, PairVerdict, Verdict


@dataclass(frozen=True, slots=True)
class JudgePrompt:
    """A versioned judge prompt. Change the text, bump `version`; grades record the version."""

    version: str  # e.g. "v3"
    system: str  # criterion, labelling rules, output format
    few_shot: tuple[LabeledExample, ...] = ()

    def render(self, example: LabeledExample) -> str:
        """The user message: few-shot examples (with `human_note` as critique) and then the
        example to grade, each with its `context` (the source pages a faithful answer must be
        supported by). Must not include the example's own `human_pass`. The message ends with
        the graded `output` (put instructions before it, or in `system`): the test fakes read
        the verdict's 'truth' from its last line."""
        raise NotImplementedError


@dataclass(frozen=True, slots=True)
class PairwisePrompt:
    """A versioned pairwise prompt: which of two answers to the same question is better."""

    version: str
    system: str

    def render(self, question: str, first: str, second: str) -> str:
        """The user message with the question and both answers labelled only "first" and
        "second" (no system names, no hint of which is the baseline)."""
        raise NotImplementedError


def parse_verdict(raw: str) -> Verdict:
    """Validate the model's reply into a `Verdict`.

    Accepts a bare JSON object or one wrapped in a ```json fence. Raises `ValueError` on invalid
    JSON, a missing/non-boolean `pass`, or an empty critique. Never guesses a verdict from prose.
    """
    raise NotImplementedError


def parse_pair_verdict(raw: str) -> PairVerdict:
    """Same rules as `parse_verdict`, for `PairVerdict` (winner must be first/second/tie)."""
    raise NotImplementedError


class Judge:
    """Pointwise binary judge for one criterion."""

    def __init__(
        self, client: JudgeClient, prompt: JudgePrompt, model: str, *, max_attempts: int = 2
    ):
        self.client = client
        self.prompt = prompt
        self.model = model
        self.max_attempts = max_attempts

    def grade(self, example: LabeledExample) -> Grade:
        """Grade one example. If the reply does not validate, re-ask up to `max_attempts` times,
        then raise `JudgeOutputError`. The `Grade` carries prompt version, model id and usage."""
        raise NotImplementedError

    def grade_all(self, examples: list[LabeledExample]) -> list[Grade]:
        """Grades in input order; one failing example must not lose the others
        (collect and raise `JudgeOutputError` at the end, listing the ids)."""
        raise NotImplementedError


class JudgeOutputError(Exception):
    """The judge never produced a valid verdict for these example ids."""

    def __init__(self, example_ids: list[str]) -> None:
        super().__init__(f"no valid verdict for: {', '.join(example_ids)}")
        self.example_ids = example_ids


class PairwiseJudge:
    """Compare two answers to the same input. Position bias is handled here."""

    def __init__(self, client: JudgeClient, prompt: PairwisePrompt, model: str) -> None:
        self.client = client
        self.prompt = prompt
        self.model = model

    def compare(self, pair_id: str, question: str, answer_a: str, answer_b: str) -> PairGrade:
        """Grade the pair in both orders (a first, then b first), parse each reply with
        `parse_pair_verdict`, map "first"/"second" back to a/b, and return both. Never shows the
        judge which answer came from which system."""
        raise NotImplementedError

    def winner(self, grade: PairGrade) -> str:
        """`"a"` / `"b"` when both orders agree, else `"tie"` (inconsistent verdicts are ties)."""
        raise NotImplementedError
