"""Request and response models shared by the API and the load probe."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """Body of `POST /v1/chat/stream`. Thinking is always on for claude-opus-5-5 and counts toward
    `max_tokens`, so the default leaves it room (streaming, so no HTTP timeout concern)."""

    prompt: str = Field(min_length=1)
    max_tokens: int = Field(default=16000, ge=1, le=64000)


class ProbeStatus(BaseModel):
    """Body of the probe endpoints. `checks` maps a dependency name to whether it is healthy."""

    status: Literal["ok", "starting", "draining", "unavailable"]
    checks: dict[str, bool] = Field(default_factory=dict)


@dataclass(frozen=True)
class StreamResult:
    """Outcome of one client stream seen by the load probe."""

    stream_id: int
    started_at: float
    finished_at: float
    events_received: int
    completed: bool
    """True only if the stream ended with the terminal `done` event."""
    error: str | None = None
