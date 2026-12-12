"""Provider-neutral request and response types."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal


@dataclass(frozen=True, slots=True)
class Message:
    role: Literal["user", "assistant"]
    content: str


@dataclass(frozen=True, slots=True)
class ChatRequest:
    messages: list[Message]
    system: str | None = None
    # Claude 5.5 models think adaptively and thinking counts toward `max_tokens`: keep it large.
    max_tokens: int = 16000
    effort: str | None = None  # Anthropic `output_config.effort` (low/medium/high/xhigh/max)
    prompt_version: str | None = None  # goes into the trace


@dataclass(frozen=True, slots=True)
class TokenUsage:
    input_tokens: int
    output_tokens: int


@dataclass(frozen=True, slots=True)
class ChatResponse:
    text: str
    usage: TokenUsage
    provider: str
    model: str
    request_id: str | None  # the provider's request id
    fallback: bool = False  # True when served by a route other than `routes[0]`


@dataclass(frozen=True, slots=True)
class StreamChunk:
    """A text delta; the last chunk has `done=True` and carries usage and metadata."""

    text: str
    done: bool = False
    usage: TokenUsage | None = None
    provider: str | None = None
    model: str | None = None
    request_id: str | None = None
    fallback: bool = False
    extra: dict[str, str] = field(default_factory=dict)
