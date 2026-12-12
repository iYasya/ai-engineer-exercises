"""Shared data types. Convention: `passed=True` is the positive class for TPR/TNR.

TPR = share of human-pass examples the judge passes; TNR = share of human-fail examples it fails.
"""

from __future__ import annotations

from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, Field


class Split(StrEnum):
    FEW_SHOT = "few_shot"  # examples shown inside the judge prompt
    DEV = "dev"  # iterate the prompt here
    TEST = "test"  # touched once, for the final report


class LabeledExample(BaseModel):
    """One output with its human verdict. The criterion is defined by the labelling guideline."""

    id: str
    input: str  # what the system was asked (e.g. the FastAPI docs question)
    output: str  # what is being judged (e.g. the answer generated from the source pages)
    # The evidence the criterion is judged against: for faithfulness, the text of the question's
    # source pages. Empty only for a criterion that needs no evidence.
    context: str = ""
    human_pass: bool
    human_note: str = ""  # the labeller's one-line reason; useful as few-shot critique
    split: Split | None = None  # filled by `split_labels`


class Verdict(BaseModel):
    """Structured output the judge must return. Field order matters: critique first, so the
    model reasons before it commits to a verdict."""

    critique: str = Field(min_length=1)
    passed: bool = Field(alias="pass")

    model_config = {"populate_by_name": True}


class PairVerdict(BaseModel):
    """Structured output of the pairwise judge, in terms of the order it was SHOWN: "first" /
    "second" answer, never "a" / "b" (the judge must not know which system wrote which)."""

    critique: str = Field(min_length=1)
    winner: Literal["first", "second", "tie"]


class Grade(BaseModel):
    """A verdict plus everything needed to reproduce it. Stored with every grade."""

    example_id: str
    verdict: Verdict
    judge_prompt_version: str
    judge_model: str
    input_tokens: int = 0
    output_tokens: int = 0
    latency_ms: float = 0.0


class PairGrade(BaseModel):
    """A pairwise verdict for one pair, graded in both orders."""

    pair_id: str
    first_order: Literal["a", "b", "tie"]  # winner when (a, b) was shown in that order
    swapped_order: Literal["a", "b", "tie"]  # winner when (b, a) was shown; mapped back to a/b
    judge_prompt_version: str
    judge_model: str

    @property
    def consistent(self) -> bool:
        """True when both orders chose the same answer. Only consistent verdicts count."""
        raise NotImplementedError
