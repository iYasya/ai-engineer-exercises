"""LLM port, a scripted fake for tests and a thin Anthropic adapter (stub).

Model roles: the main answer role (`generate`, `stream`) uses `DEFAULT_MODEL` (Opus 5.5, where
quality matters); the bulk role (`classify`, 1000 calls in the style benchmark) uses
`CLASSIFY_MODEL` (Haiku 5.5, cheap). Ids live here, not inline in calls. Opus 5.5 always thinks
(thinking tokens count toward `max_tokens`, use ~16000 plus `output_config.effort`) and takes no
`temperature`; Haiku 5.5 also rejects non-default sampling parameters, so use `effort="low"`.
"""

from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator, Sequence
from typing import Literal, Protocol

from anthropic import AsyncAnthropic

Effort = Literal["low", "medium", "high", "xhigh", "max"]

DEFAULT_MODEL = "claude-opus-5-5"
CLASSIFY_MODEL = "claude-haiku-5-5"
MAX_TOKENS = 16000
"""Both models think adaptively and thinking counts toward `max_tokens`, so leave room."""
DEFAULT_EFFORT: Effort = "medium"
CLASSIFY_EFFORT: Effort = "low"


class LlmClient(Protocol):
    async def generate(self, prompt: str) -> str:
        """Return the full completion. Raise `RateLimitedError` / `UnavailableError` on provider
        failures."""
        ...

    def stream(self, prompt: str) -> AsyncIterator[str]:
        """Yield tokens. Cancelling the consumer must stop the underlying call."""
        ...

    async def classify(self, text: str) -> str:
        """Return one short label for `text` (the bulk, cheap model role)."""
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

    async def classify(self, text: str) -> str:
        self.calls += 1
        return "other"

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
    """Adapter over `anthropic.AsyncAnthropic`: `DEFAULT_MODEL` for answers, `CLASSIFY_MODEL` for
    classification. Every call sends `max_tokens=self.max_tokens` and
    `output_config={"effort": ...}` (`effort` for answers, `classify_effort` for classification);
    no `temperature`. The client is injected so no API key is read at import time. Not used in
    tests."""

    def __init__(
        self,
        client: AsyncAnthropic,
        model: str = DEFAULT_MODEL,
        classify_model: str = CLASSIFY_MODEL,
        *,
        max_tokens: int = MAX_TOKENS,
        effort: Effort = DEFAULT_EFFORT,
        classify_effort: Effort = CLASSIFY_EFFORT,
    ) -> None:
        self.client = client
        self.model = model
        self.classify_model = classify_model
        self.max_tokens = max_tokens
        self.effort = effort
        self.classify_effort = classify_effort

    async def generate(self, prompt: str) -> str:
        """Map `anthropic.RateLimitError` -> `RateLimitedError`, connection errors ->
        `UnavailableError`."""
        raise NotImplementedError

    def stream(self, prompt: str) -> AsyncIterator[str]:
        raise NotImplementedError

    async def classify(self, text: str) -> str:
        """Same error mapping as `generate`, on `classify_model` with `classify_effort`, no
        sampling parameters."""
        raise NotImplementedError
