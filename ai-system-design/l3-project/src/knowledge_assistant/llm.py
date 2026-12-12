"""The LLM client seam. The gateway talks to `LlmClient`; tests plug in a scripted fake."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Protocol

# Model ids live here, not in the call sites. The gateway routes between the two tiers (see
# `routing.RoutingConfig`): the small model is a cheap bulk tier for ordinary questions, the large
# one is the main answer model where quality matters. You choose the fallback models yourself.
SMALL_MODEL = "claude-haiku-5-5"
LARGE_MODEL = "claude-opus-5-5"

Effort = Literal["low", "medium", "high", "xhigh", "max"]
EFFORT_BY_MODEL: dict[str, Effort] = {SMALL_MODEL: "low", LARGE_MODEL: "medium"}


@dataclass(frozen=True, slots=True)
class LlmRequest:
    model: str
    prompt: str
    max_tokens: int
    # Sent as `output_config={"effort": ...}`. Both models default to "medium"; the gateway sets
    # EFFORT_BY_MODEL[model] so the small tier runs at "low".
    effort: Effort = "medium"


@dataclass(frozen=True, slots=True)
class LlmResponse:
    text: str
    model: str
    input_tokens: int
    output_tokens: int


class LlmError(Exception):
    """Provider failure. `retryable` is True for 429/5xx/timeouts, False for invalid requests."""

    def __init__(self, message: str, *, retryable: bool) -> None:
        super().__init__(message)
        self.retryable = retryable


class LlmClient(Protocol):
    async def complete(self, request: LlmRequest) -> LlmResponse: ...


class AnthropicLlm:
    """Adapter over `anthropic.AsyncAnthropic` (SDK retries off). Maps SDK errors to `LlmError`.

    No `temperature`, `top_p` or `top_k`: Opus 5.5 rejects them and Haiku 5.5 rejects non-default
    values. Both models think adaptively and thinking tokens count toward `max_tokens`, so the
    gateway's `max_tokens` must leave room for it (Opus 5.5 cannot turn thinking off; pass
    `request.effort` as `output_config={"effort": ...}`, "low" on the small tier). Check
    `stop_reason`: `max_tokens` before any text is a failure, not an empty answer.
    """

    def __init__(self, api_key: str) -> None:
        raise NotImplementedError

    async def complete(self, request: LlmRequest) -> LlmResponse:
        raise NotImplementedError
