"""LLM port, a scripted fake for tests and a thin Anthropic adapter (stub)."""

from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator, Sequence
from typing import Protocol

DEFAULT_MODEL = "claude-opus-5-5"


class LlmClient(Protocol):
    async def generate(self, prompt: str) -> str:
        """Return the full completion. Raise `RateLimitedError` / `UnavailableError` on provider
        failures."""
        ...

    def stream(self, prompt: str) -> AsyncIterator[str]:
        """Yield tokens. Cancelling the consumer must stop the underlying call."""
        ...


class FakeLlm:
    """Working fake: answers with `tokens`, counts calls, records a stream stopped early
    (task cancelled or generator closed before the last token) in `cancelled`."""

    def __init__(self, tokens: Sequence[str] = ("Hello", " ", "world"), delay: float = 0.0) -> None:
        self.tokens = list(tokens)
        self.delay = delay
        self.calls = 0
        self.cancelled = False

    async def generate(self, prompt: str) -> str:
        self.calls += 1
        return "".join(self.tokens)

    async def stream(self, prompt: str) -> AsyncIterator[str]:
        self.calls += 1
        finished = False
        try:
            for token in self.tokens:
                await asyncio.sleep(self.delay)
                yield token
            finished = True
        finally:
            # Task cancellation (CancelledError) and `aclose()` from a consumer that stops early
            # (GeneratorExit) both land here before the last token.
            if not finished:
                self.cancelled = True


class AnthropicLlm:
    """Adapter over `anthropic.AsyncAnthropic` (default `DEFAULT_MODEL`). Not used in tests."""

    def __init__(self, model: str = DEFAULT_MODEL) -> None:
        self.model = model

    async def generate(self, prompt: str) -> str:
        """Map `anthropic.RateLimitError` -> `RateLimitedError`, connection errors ->
        `UnavailableError`."""
        raise NotImplementedError

    def stream(self, prompt: str) -> AsyncIterator[str]:
        raise NotImplementedError
