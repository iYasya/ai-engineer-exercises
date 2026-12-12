"""Step 6: the eval set, the judge, its calibration and the per-mode report."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

from graphrag_lab.models import RetrievalMode
from graphrag_lab.protocols import LLM
from graphrag_lab.retrieval import RagService


class QuestionKind(StrEnum):
    SINGLE_HOP = "single_hop"
    MULTI_HOP = "multi_hop"
    GLOBAL = "global"


@dataclass(frozen=True, slots=True)
class EvalQuestion:
    id: str
    kind: QuestionKind
    question: str
    reference: str  # the gold answer used by the judge


@dataclass(frozen=True, slots=True)
class Verdict:
    question_id: str
    mode: RetrievalMode
    correct: bool
    rationale: str


@dataclass(frozen=True, slots=True)
class Calibration:
    """Judge versus manual labels. Record `agreement` and `cohens_kappa` in the README."""

    n: int
    agreement: float
    cohens_kappa: float


def load_eval_set(path: Path) -> list[EvalQuestion]:
    """Read JSONL. Raises `ValueError` naming the line for bad rows or duplicate ids."""
    raise NotImplementedError


MIN_PER_KIND = 20
MIN_CALIBRATION = 30


def check_eval_set(
    questions: list[EvalQuestion], minimum: int = 60, per_kind: int = MIN_PER_KIND
) -> None:
    """Raise `ValueError` if fewer than `minimum` questions or a kind has fewer than `per_kind`
    (20 by default: single-hop, multi-hop and global each need 20+)."""
    raise NotImplementedError


def judge(llm: LLM, question: EvalQuestion, answer: str) -> tuple[bool, str]:
    """LLM-as-judge (`llm` is built for `LLMRole.JUDGE`): is `answer`
    consistent with the reference? Returns (correct, rationale)."""
    raise NotImplementedError


def calibrate(judged: dict[str, bool], manual: dict[str, bool]) -> Calibration:
    """Agreement and Cohen's kappa over the ids present in both. Raises `ValueError` if fewer
    than `MIN_CALIBRATION` (30) ids are common: a smaller manual sample proves nothing."""
    raise NotImplementedError


def run_eval(
    service: RagService, llm: LLM, questions: list[EvalQuestion], modes: list[RetrievalMode]
) -> list[Verdict]:
    """Every question in every mode, judged. A failing call counts as incorrect, not as a crash."""
    raise NotImplementedError


def accuracy_table(
    verdicts: list[Verdict], questions: list[EvalQuestion]
) -> dict[tuple[RetrievalMode, QuestionKind], float]:
    """Share of correct verdicts per (mode, kind). Pairs without verdicts are absent."""
    raise NotImplementedError
