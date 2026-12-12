"""Product event schema and shared result types.

Every event carries `trace_id` (the join key to the LLM trace), `feature`, `prompt_version` and
`model_version`. The five event types of the project are separate classes discriminated by `name`.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Annotated, Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field


class _EventBase(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    event_id: str
    occurred_at: AwareDatetime  # timezone-aware; store and compare in UTC
    user_id: str
    segment: str  # user segment used to slice metrics (for example "free" / "pro")
    feature: str
    trace_id: str
    prompt_version: str
    model_version: str


class SuggestionShown(_EventBase):
    name: Literal["ai_suggestion_shown"] = "ai_suggestion_shown"
    suggestion_id: str


class SuggestionAccepted(_EventBase):
    name: Literal["ai_suggestion_accepted"] = "ai_suggestion_accepted"
    suggestion_id: str


class SuggestionEdited(_EventBase):
    """The user saved a final text that differs from the AI text."""

    name: Literal["ai_suggestion_edited"] = "ai_suggestion_edited"
    suggestion_id: str
    ai_text: str
    final_text: str


class SuggestionDismissed(_EventBase):
    name: Literal["ai_suggestion_dismissed"] = "ai_suggestion_dismissed"
    suggestion_id: str


class TaskCompleted(_EventBase):
    name: Literal["task_completed"] = "task_completed"
    task_id: str
    duration_seconds: float
    used_ai: bool


ProductEvent = Annotated[
    SuggestionShown | SuggestionAccepted | SuggestionEdited | SuggestionDismissed | TaskCompleted,
    Field(discriminator="name"),
]


@dataclass(frozen=True)
class MetricDefinition:
    """Exact definition of one metric in the tree (project part 3)."""

    name: str
    kind: str  # "outcome" | "driver" | "guardrail"
    numerator: str
    denominator: str
    window_days: int
    owner: str


@dataclass(frozen=True)
class SegmentRate:
    """A rate for one (feature, segment) slice. `denominator == 0` means undefined, rate is None."""

    feature: str
    segment: str
    numerator: int
    denominator: int
    rate: float | None
