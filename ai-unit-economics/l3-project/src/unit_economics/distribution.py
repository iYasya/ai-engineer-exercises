"""Per-user monthly cost distribution for one plan."""

from __future__ import annotations

from collections.abc import Sequence

from pydantic import BaseModel

from unit_economics.models import LogEntry
from unit_economics.pricing import PriceTable


class DistributionSummary(BaseModel):
    n_users: int
    p50: float
    p90: float
    p99: float
    max: float
    top_1pct_share: float  # share of total spend from the top 1% of users, 0..1


def monthly_cost_per_user(
    entries: Sequence[LogEntry], prices: PriceTable, *, plan: str, month: str
) -> dict[str, float]:
    """Total USD per user for one plan and month. Users with no entries are absent."""
    raise NotImplementedError


def percentile(values: Sequence[float], q: float) -> float:
    """Percentile with linear interpolation, `q` in 0..100. Raises `ValueError` on an empty
    sequence or `q` out of range."""
    raise NotImplementedError


def summarize(costs: dict[str, float]) -> DistributionSummary:
    """p50/p90/p99/max and the top-1% share. The top 1% is at least one user
    (`ceil(n * 0.01)`). Raises `ValueError` on empty input or zero total spend."""
    raise NotImplementedError
