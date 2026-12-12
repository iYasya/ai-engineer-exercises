"""LLM client with a controlled-outage contract."""

from __future__ import annotations

import asyncio
import time
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import Protocol

from anthropic import AsyncAnthropic

from doc_app.models import LlmAnswer


class LlmUnavailable(Exception):
    """The provider is down, rate-limited past the retry budget, or timed out. Callers map it
    to a controlled response (HTTP 503 with `Retry-After`, or a job retry), never a 500."""


class Llm(Protocol):
    """What the worker needs from an LLM; `LlmClient` implements it, tests pass a fake."""

    async def complete(self, prompt: str) -> LlmAnswer: ...


@dataclass(frozen=True)
class LlmPrices:
    """USD per 1M tokens for the configured model, copied from the provider's pricing page
    (`Settings.llm_input_usd_per_mtok` / `llm_output_usd_per_mtok`); never hard-coded."""

    input_usd_per_mtok: float
    output_usd_per_mtok: float


class LlmClient:
    """Thin wrapper around `AsyncAnthropic`.

    Contract:
    - every call has a hard timeout (`llm_timeout_seconds`);
    - transient errors (timeout, connection, 429, 5xx) are retried with backoff, bounded;
    - after the retries, raises `LlmUnavailable` (never a raw SDK error, never hangs);
    - a circuit breaker: after N consecutive failures calls fail fast with `LlmUnavailable`
      for a cool-down, then one probe call is let through;
    - every call (success or failure) goes through `record_llm_call` and inside a span;
    - `cost_usd` is computed from the response usage and `prices`.

    `clock` and `sleep` are injected so tests can drive the backoff and the cool-down without
    real waiting.
    """

    def __init__(
        self,
        client: AsyncAnthropic,
        model: str,
        timeout_seconds: float,
        *,
        prices: LlmPrices,
        max_retries: int = 2,
        failure_threshold: int = 5,
        cooldown_seconds: float = 30.0,
        clock: Callable[[], float] = time.monotonic,
        sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
    ) -> None:
        raise NotImplementedError

    async def complete(self, prompt: str) -> LlmAnswer:
        """Return the model answer with usage, latency and cost.

        Raises:
            LlmUnavailable: see the class contract.
        """
        raise NotImplementedError
