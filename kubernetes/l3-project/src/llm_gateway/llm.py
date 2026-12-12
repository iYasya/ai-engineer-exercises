"""LLM provider boundary. The app depends on the `TokenStreamer` protocol, so tests and the
load test use a deterministic fake instead of the network."""

from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator
from typing import Literal, Protocol

from anthropic import AsyncAnthropic

from llm_gateway.settings import Settings


class ProviderUnavailable(Exception):
    """The provider failed or timed out. Must never make liveness fail."""


class TokenStreamer(Protocol):
    def stream(self, prompt: str, max_tokens: int) -> AsyncIterator[str]:
        """Yield text deltas. Raise `ProviderUnavailable` on provider errors or timeouts."""
        ...


class AnthropicStreamer:
    """`TokenStreamer` over the Anthropic Messages streaming API."""

    def __init__(
        self,
        client: AsyncAnthropic,
        model: str,
        timeout_seconds: float,
        effort: Literal["low", "medium", "high", "xhigh", "max"] = "medium",
    ) -> None:
        self._client = client
        self._model = model
        self._timeout = timeout_seconds
        self._effort = effort

    def stream(self, prompt: str, max_tokens: int) -> AsyncIterator[str]:
        """Stream text deltas of one completion via `client.messages.stream(...)` with
        `model`, `max_tokens`, `output_config={"effort": effort}` and the prompt (no `temperature`:
        current models reject it; thinking cannot be disabled on Opus 5.5, `effort` sets depth).
        Yield only text deltas; thinking blocks are skipped.

        Raises:
            ProviderUnavailable: API error, connection error or timeout (wrap them).
        """
        raise NotImplementedError


class ScriptedStreamer:
    """Working fake provider for load tests and rollouts (`LLM_PROVIDER=fake`): streams `tokens`
    text deltas with `delay_seconds` between them, no network and no key. Test infrastructure,
    not the learner's work."""

    def __init__(self, tokens: int = 600, delay_seconds: float = 0.1) -> None:
        self._tokens = tokens
        self._delay = delay_seconds

    def stream(self, prompt: str, max_tokens: int) -> AsyncIterator[str]:
        return self._stream(min(self._tokens, max_tokens))

    async def _stream(self, count: int) -> AsyncIterator[str]:
        for i in range(count):
            await asyncio.sleep(self._delay)
            yield f"tok{i} "


def build_streamer(settings: Settings) -> TokenStreamer:
    """Pick the provider: `ScriptedStreamer(fake_tokens, fake_token_delay_seconds)` from settings
    for `llm_provider == "fake"`, otherwise an `AnthropicStreamer` over `AsyncAnthropic` with the
    key from `settings.anthropic_api_key` (the model id comes from `settings.llm_model`, this is
    the main answer role so it stays Opus; never inline). Raises `ValueError` if the provider is
    `anthropic` and the key is missing."""
    raise NotImplementedError
