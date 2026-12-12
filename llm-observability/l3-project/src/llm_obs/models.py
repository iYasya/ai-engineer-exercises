"""Plain data types shared by the app, the LLM client and the instrumentation."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from pydantic import BaseModel, Field


class Usage(BaseModel, frozen=True):
    input_tokens: int = Field(ge=0)
    output_tokens: int = Field(ge=0)


class LlmRequest(BaseModel, frozen=True):
    """One LLM call. `feature` is a low-cardinality product label ("summarize", "chat"); `user_id`
    is high-cardinality and must only ever end up on spans, never on metric attributes."""

    model: str
    prompt: str
    feature: str
    user_id: str | None = None
    # Thinking is always on for claude-opus-5-5 and counts toward `max_tokens`, so keep it large;
    # depth is set with `effort` (sent as `output_config={"effort": ...}`), never `temperature`.
    max_tokens: int = 16000
    effort: Literal["low", "medium", "high", "xhigh", "max"] = "medium"


class LlmResponse(BaseModel, frozen=True):
    text: str
    usage: Usage
    response_model: str  # the concrete model that answered (may differ from the requested alias)
    provider: str = "anthropic"


@dataclass(frozen=True, slots=True)
class StreamChunk:
    text: str
    # Set only on the final chunk.
    usage: Usage | None = None
    response_model: str | None = None


class LlmError(Exception):
    """A provider failure. `error_type` is the low-cardinality value for `error.type` and the
    metric `status` ("rate_limit", "timeout", "server_error", ...)."""

    def __init__(self, error_type: str, message: str = "") -> None:
        super().__init__(message or error_type)
        self.error_type = error_type
