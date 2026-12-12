"""Core value objects. Everything here is immutable: a published artifact never changes."""

from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

# Model ids live here, not inline in calls. The drafter is the main answer role where quality
# matters, so it stays Opus 5.5 (thinking cannot be disabled and counts toward `max_tokens`; use
# `effort`, no `temperature`). The online judge is a bulk role (it scores many served replies), so
# it defaults to Haiku 5.5.
DEFAULT_MODEL_SNAPSHOT = "claude-opus-5-5"
JUDGE_MODEL = "claude-haiku-5-5"


class Frozen(BaseModel):
    model_config = ConfigDict(frozen=True)


class PromptVersion(Frozen):
    """One immutable prompt text. `version` is assigned by the registry, starting at 1."""

    name: str
    version: int
    text: str


class ModelParams(Frozen):
    """A pinned model id plus request parameters. Never an alias like `latest`.

    No `temperature`: current Claude models (Opus 5.5 included) reject sampling parameters with a
    400; depth is set with `effort` (sent as `output_config={"effort": ...}`). Thinking cannot be
    turned off on Opus 5.5 and counts toward `max_tokens`, so the default leaves it room."""

    model: str = DEFAULT_MODEL_SNAPSHOT
    effort: Literal["low", "medium", "high", "xhigh", "max"] = "medium"
    max_tokens: int = 16000


class ModelPrice(Frozen):
    """USD per one million tokens. You fill the table from the current price list; there are no
    defaults on purpose."""

    input_per_mtok: float
    output_per_mtok: float


class ReleaseBundle(Frozen):
    """Prompt version + model params + tool schema version as ONE versioned object.

    `bundle_id` is a content hash of the other fields (stable across processes, independent of
    field order), so equal content always gives the same id. It lands in every trace.
    """

    bundle_id: str
    prompt: PromptVersion
    params: ModelParams
    tool_schema_version: str


class Request(Frozen):
    user_id: str
    ticket_text: str


class Completion(Frozen):
    text: str
    input_tokens: int
    output_tokens: int


class CallRecord(Frozen):
    """One served call: the trace and the response log in one row."""

    trace_id: str
    user_id: str
    bundle_id: str
    role: Literal["primary", "shadow"]
    started_at: datetime
    latency_ms: float
    cost_usd: float
    error: str | None = None
    judge_pass: bool | None = None
    reply: str | None = None


class ReleaseEvent(Frozen):
    """One row of the release log: who changed what, when, and why."""

    at: datetime
    actor: str
    action: Literal["publish", "label", "rollout", "advance", "rollback", "gate"]
    detail: dict[str, str] = Field(default_factory=dict)
