"""LLM client with a controlled-outage contract.

Model: the worker summarises many documents, a bulk role, so the default is `claude-haiku-5-5`
(`Settings.llm_model`); the id is configuration, never inline. Haiku 5.5 thinks adaptively by
default and rejects non-default sampling parameters: send no `temperature`, send
`output_config={"effort": effort}` (`Settings.llm_effort`, default `low`) and `max_tokens`
(`Settings.llm_max_tokens`, 16000, room for thinking).
"""

from __future__ import annotations

import asyncio
import time
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import Literal, Protocol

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
    - every call has a hard timeout (`llm_timeout_seconds`, 10 s);
    - transient errors (timeout, connection, 429, 5xx) are retried with backoff, 3 retries;
    - after the retries, raises `LlmUnavailable` (never a raw SDK error, never hangs);
    - every call (success or failure) goes through `record_llm_call` and is logged with the
      current request id;
    - `cost_usd` is computed from the response usage and `prices`.

    `clock` and `sleep` are injected so tests can measure latency and drive the backoff without
    real waiting. This class owns the retries: build `AsyncAnthropic(max_retries=0)`, or the
    SDK's own 2 retries multiply the 3 here.
    """

    def __init__(
        self,
        client: AsyncAnthropic,
        model: str,
        timeout_seconds: float,
        *,
        prices: LlmPrices,
        max_tokens: int = 16000,
        effort: Literal["low", "medium", "high", "xhigh", "max"] = "low",
        max_retries: int = 3,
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
