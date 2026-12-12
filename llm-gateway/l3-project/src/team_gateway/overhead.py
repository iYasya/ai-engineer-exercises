"""Measure the gateway's own overhead (the documented p95)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class OverheadReport:
    n: int
    p50_s: float
    p95_s: float


async def measure_overhead(base_url: str, api_key: str, model: str, n: int) -> OverheadReport:
    """Send `n` sequential requests through `base_url` to a zero-latency fake upstream and
    return the p50/p95 of (total time - upstream time), from the gateway's audit records or
    a response header you add. Live load testing (k6/Locust, TTFT) is outside this function.
    """
    raise NotImplementedError
