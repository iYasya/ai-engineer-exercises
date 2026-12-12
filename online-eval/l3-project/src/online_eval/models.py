"""Shared data types. The feature under evaluation is the eval-design Bitext ticket classifier
behind a FastAPI endpoint; swap the domain if you evaluate another feature, but keep the shape."""

from __future__ import annotations

from datetime import date
from enum import StrEnum

from pydantic import AwareDatetime, BaseModel, Field


class Variant(StrEnum):
    CONTROL = "control"
    TREATMENT = "treatment"


class FeedbackKind(StrEnum):
    # explicit
    THUMBS_UP = "thumbs_up"
    THUMBS_DOWN = "thumbs_down"
    # implicit
    REGENERATE = "regenerate"
    EDIT = "edit"
    ESCALATION = "escalation"

    @property
    def is_negative(self) -> bool:
        return self in {
            FeedbackKind.THUMBS_DOWN,
            FeedbackKind.REGENERATE,
            FeedbackKind.EDIT,
            FeedbackKind.ESCALATION,
        }


class TraceRecord(BaseModel):
    """One logged answer. `trace_id` is the primary key every other record points to."""

    trace_id: str
    user_id: str
    created_at: AwareDatetime  # timezone-aware; days are counted in UTC
    input_text: str
    output_text: str
    prompt_version: str
    model_version: str
    variant: Variant
    experiment: str | None = None
    guardrail_fired: bool = False
    latency_ms: int = 0
    cost_usd: float = 0.0


class FeedbackEvent(BaseModel):
    trace_id: str
    kind: FeedbackKind
    created_at: AwareDatetime
    comment: str | None = None


class ReviewReason(StrEnum):
    RANDOM = "random"
    NEGATIVE_FEEDBACK = "negative_feedback"
    GUARDRAIL = "guardrail"


class ReviewItem(BaseModel):
    """One queue entry. A trace appears once per day even if several reasons apply."""

    trace_id: str
    day: date
    reasons: frozenset[ReviewReason] = Field(min_length=1)


class JudgeVerdict(BaseModel):
    trace_id: str
    judge_version: str
    passed: bool
    reasoning: str


class DailyPassRate(BaseModel):
    day: date
    prompt_version: str
    judged: int
    passed: int

    @property
    def pass_rate(self) -> float:
        return self.passed / self.judged
