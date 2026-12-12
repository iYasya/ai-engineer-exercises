"""Time-to-first-audio and cache metrics."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class MetricsSnapshot:
    """What `GET /metrics` returns. Percentiles are `None` until there is a sample."""

    ttfa_p50_s: float | None
    ttfa_p95_s: float | None
    cache_hits: int
    cache_misses: int
    cache_hit_rate: float  # hits / (hits + misses); 0.0 with no lookups
    fallbacks: int


class Metrics:
    """In-process counters. Must be safe to call from concurrent requests."""

    def record_ttfa(self, seconds: float) -> None:
        """Record time from request start to the first audio chunk. Negative is `ValueError`."""
        raise NotImplementedError

    def record_cache(self, *, hit: bool) -> None:
        raise NotImplementedError

    def record_fallback(self) -> None:
        raise NotImplementedError

    def snapshot(self) -> MetricsSnapshot:
        """Percentiles by nearest-rank over all recorded samples; document the method."""
        raise NotImplementedError
