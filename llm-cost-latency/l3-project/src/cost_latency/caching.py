"""Prompt caching (Anthropic `cache_control`), a response cache and savings accounting."""

from __future__ import annotations

from collections.abc import Awaitable, Callable, Sequence
from datetime import datetime
from typing import Any, Protocol

from pydantic import BaseModel

from cost_latency.models import ExtractionRequest, ExtractionResult, TokenUsage
from cost_latency.pricing import PriceTable
from cost_latency.usage import UsageRecorder


def build_system_blocks(instructions: str) -> list[dict[str, Any]]:
    """The `system` parameter as one text block with `cache_control={"type": "ephemeral"}`.

    Everything before and including the breakpoint must be identical across requests: keep
    per-document data out of it. Raises `ValueError` for empty instructions.
    """
    raise NotImplementedError


def response_cache_key(request: ExtractionRequest, *, model: str) -> str:
    """Stable hash of everything that changes the answer: instructions, document, model and
    request parameters. NOT `user_id`: two users sending the same document share the entry."""
    raise NotImplementedError


class ResponseCache(Protocol):
    """Key-value store with TTL. In-memory here; Redis in production."""

    def get(self, key: str) -> ExtractionResult | None: ...

    def put(self, key: str, value: ExtractionResult, *, ttl_s: float) -> None: ...


class InMemoryResponseCache:
    """Dict-backed `ResponseCache` with expiry based on the injected `clock`.

    `get` returns the stored result unchanged (its original `model` and `usage`, which the
    ledger needs to price the avoided call) and never returns an expired entry.
    """

    def __init__(self, clock: Callable[[], float]) -> None:
        raise NotImplementedError

    def get(self, key: str) -> ExtractionResult | None:
        raise NotImplementedError

    def put(self, key: str, value: ExtractionResult, *, ttl_s: float) -> None:
        raise NotImplementedError


class SavingsSummary(BaseModel):
    prompt_cache_savings_usd: float
    response_cache_savings_usd: float
    spent_usd: float

    @property
    def total_saved_usd(self) -> float:
        return self.prompt_cache_savings_usd + self.response_cache_savings_usd


class MechanismSavings(BaseModel):
    mechanism: str  # "prompt cache" | "response cache"
    requests: int
    cost_without_cache: float
    cost_with_cache: float

    @property
    def saving_pct(self) -> float:
        """100 * (without - with) / without; 0.0 when `cost_without_cache` is 0."""
        raise NotImplementedError


class SavingsLedger:
    """Documents the savings: what each optimisation avoided compared with a plain call.

    - prompt cache: `cost_without_cache(usage) - cost(usage)` for every real call (can be
      negative on a cache write: that is the price of the first call, report it honestly);
    - response cache: the cost of the original call, counted every time its entry is served.
    """

    def __init__(self, prices: PriceTable) -> None:
        raise NotImplementedError

    def record_call(self, model: str, usage: TokenUsage) -> None:
        raise NotImplementedError

    def record_response_hit(self, original_model: str, original_usage: TokenUsage) -> None:
        raise NotImplementedError

    def summary(self) -> SavingsSummary:
        raise NotImplementedError

    def by_mechanism(self) -> list[MechanismSavings]:
        """One row per mechanism: the requests it touched and the cost without and with it."""
        raise NotImplementedError


def format_savings(rows: Sequence[MechanismSavings]) -> str:
    """A table: `mechanism | requests | cost_without_cache | cost_with_cache | saving_%`."""
    raise NotImplementedError


class CachedExtractor:
    """Wraps a router-like `extract` with the response cache.

    Hit: record a ledger hit with the stored result's `model`/`usage`, record a zero-cost
    `from_cache` `UsageRecord` in `recorder` (timestamp from `now`), and return a copy flagged
    `from_cache=True` with zero usage and zero latency.
    Miss: call the inner extractor, store the result (not on failure), record it in the ledger.
    Identical concurrent requests may both miss; that is acceptable, say so in a comment.
    """

    def __init__(
        self,
        inner: Callable[[ExtractionRequest], Awaitable[ExtractionResult]],
        cache: ResponseCache,
        ledger: SavingsLedger,
        *,
        recorder: UsageRecorder,
        prices: PriceTable,
        now: Callable[[], datetime],
        ttl_s: float = 3600.0,
    ) -> None:
        raise NotImplementedError

    async def extract(self, request: ExtractionRequest) -> ExtractionResult:
        raise NotImplementedError
