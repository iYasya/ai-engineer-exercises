"""The LLM client seam. The gateway talks to `LlmClient`; tests plug in a scripted fake."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

DEFAULT_MODEL = "claude-opus-5-5"


@dataclass(frozen=True, slots=True)
class LlmRequest:
    model: str
    prompt: str
    max_tokens: int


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
    """Adapter over `anthropic.AsyncAnthropic` (SDK retries off). Maps SDK errors to `LlmError`."""

    def __init__(self, api_key: str) -> None:
        raise NotImplementedError

    async def complete(self, request: LlmRequest) -> LlmResponse:
        raise NotImplementedError
