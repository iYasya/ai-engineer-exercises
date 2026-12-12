"""Usage/cost recorder and the cost + p50/p95 latency report."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime
from typing import Protocol

from pydantic import BaseModel

from cost_latency.models import TokenUsage
from cost_latency.pricing import PriceTable


class UsageRecord(BaseModel):
    """One model call (a cache hit is recorded too, with zero tokens and `from_cache=True`)."""

    at: datetime
    feature: str
    user_id: str
    model: str
    usage: TokenUsage
    cost_usd: float
    latency_s: float
    from_cache: bool = False
    escalated: bool = False  # the call was the large-model retry after a validation failure


class UsageRecorder(Protocol):
    """Where records go. In-memory here; PostgreSQL in production."""

    def record(self, record: UsageRecord) -> None: ...

    def records(self) -> Sequence[UsageRecord]: ...


class InMemoryUsageRecorder:
    """List-backed `UsageRecorder`. `record` must not mutate or share the caller's object."""

    def __init__(self) -> None:
        raise NotImplementedError

    def record(self, record: UsageRecord) -> None:
        raise NotImplementedError

    def records(self) -> Sequence[UsageRecord]:
        raise NotImplementedError


def make_record(
    *,
    prices: PriceTable,
    feature: str,
    user_id: str,
    model: str,
    usage: TokenUsage,
    latency_s: float,
    at: datetime,
    from_cache: bool = False,
    escalated: bool = False,
) -> UsageRecord:
    """Build a record and compute `cost_usd` from `prices` (0.0 for a cache hit)."""
    raise NotImplementedError


def percentile(values: Sequence[float], q: float) -> float:
    """The q-th percentile (0 <= q <= 100) by linear interpolation. Raises `ValueError` if empty
    or if q is out of range."""
    raise NotImplementedError


@dataclass(frozen=True)
class FeatureReport:
    feature: str
    calls: int
    cost_usd: float
    p50_latency_s: float
    p95_latency_s: float
    cached_token_share: float  # cache_read / (input + cache_read + cache_creation)


def build_report(records: Sequence[UsageRecord]) -> list[FeatureReport]:
    """Group by feature. Latency percentiles are over real model calls only (not cache hits);
    cost is summed over all records. Sorted by cost descending. Empty input gives `[]`."""
    raise NotImplementedError


def cost_by_user(records: Sequence[UsageRecord]) -> dict[str, float]:
    """Total USD per `user_id`."""
    raise NotImplementedError


def format_report(reports: Sequence[FeatureReport]) -> str:
    """A plain-text table of `build_report` output, for the console or a docs page."""
    raise NotImplementedError
