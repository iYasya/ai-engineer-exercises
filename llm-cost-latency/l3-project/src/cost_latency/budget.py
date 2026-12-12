"""Hard token budgets: per request (before sending) and per user (rolling spend)."""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from dataclasses import dataclass

from anthropic import AsyncAnthropic

from cost_latency.models import ExtractionRequest, ExtractionResult


class BudgetExceeded(Exception):
    """A request was refused before any model call. `scope` is `"request"` or `"user"`."""

    def __init__(self, scope: str, limit: int, needed: int) -> None:
        super().__init__(f"{scope} token budget exceeded: needs {needed}, limit {limit}")
        self.scope = scope
        self.limit = limit
        self.needed = needed


@dataclass(frozen=True)
class BudgetConfig:
    max_input_tokens_per_request: int
    max_output_tokens_per_request: int
    max_tokens_per_user_per_day: int


class TokenBudget:
    """Enforces `BudgetConfig`. Stateful per user; the day window comes from the injected clock."""

    def __init__(self, config: BudgetConfig, *, clock: Callable[[], float]) -> None:
        raise NotImplementedError

    def check(
        self, request: ExtractionRequest, *, input_tokens: int, max_output_tokens: int
    ) -> None:
        """Raise `BudgetExceeded("request", ...)` if `input_tokens` (counted beforehand, see
        `count_input_tokens`) or `max_output_tokens` (the `max_tokens` the call will send, i.e.
        the worst-case output) exceeds the request limits, and `BudgetExceeded("user", ...)` if
        the user's spend plus this worst case (`input_tokens + max_output_tokens`) exceeds the
        daily limit. Raises before anything is charged."""
        raise NotImplementedError

    def charge(self, user_id: str, result: ExtractionResult) -> None:
        """Add the real tokens of a finished call (input + output + cache) to the user's day."""
        raise NotImplementedError

    def remaining(self, user_id: str) -> int:
        raise NotImplementedError


async def count_input_tokens(
    client: AsyncAnthropic, request: ExtractionRequest, *, model: str
) -> int:
    """Count the request's input tokens before sending it (`client.messages.count_tokens`).

    Count the same payload the feature sends (system blocks from `build_system_blocks` plus the
    document as the user message), or the number does not match the bill. Tests pass the
    autospecced client from `scripted_client` with `messages.count_tokens` scripted.
    """
    raise NotImplementedError


class BudgetedExtractor:
    """Wraps a router-like `extract`: count tokens, `check`, call, `charge`.

    A refused request makes no model call and is not recorded as spend. Cache hits must not be
    charged to the user's budget (decide the wiring order with `CachedExtractor` and test it).
    """

    def __init__(
        self,
        inner: Callable[[ExtractionRequest], Awaitable[ExtractionResult]],
        budget: TokenBudget,
        *,
        count_tokens: Callable[[ExtractionRequest], Awaitable[int]],
        max_output_tokens: int,
    ) -> None:
        """`count_tokens` is usually `count_input_tokens` bound to a client and the model the
        request will try first; tests pass a plain async function. `max_output_tokens` is the
        `max_tokens` the inner feature sends (e.g. `AnthropicExtractionFeature(max_tokens=...)`);
        it is passed to `TokenBudget.check` as the worst-case output."""
        raise NotImplementedError

    async def extract(self, request: ExtractionRequest) -> ExtractionResult:
        raise NotImplementedError
