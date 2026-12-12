"""Reproducible workload generation."""

from __future__ import annotations

from inference_report.models import LengthDistribution, RequestSpec


def sample_requests(dist: LengthDistribution, n: int, seed: int) -> list[RequestSpec]:
    """Draw `n` requests from `dist`.

    Same `(dist, n, seed)` must give the same list. Lengths are clipped to the distribution's
    bounds. About `shared_prefix_fraction` of the requests (drawn with the same seed) carry
    `shared_prefix_tokens` and have an input at least that long; the rest carry 0. Raises
    ValueError for n < 1 or inconsistent bounds (min > max).
    """
    raise NotImplementedError


def arrival_times(n: int, request_rate: float, seed: int) -> list[float]:
    """Poisson arrival offsets in seconds, increasing, starting after 0.

    `request_rate` is requests per second and must be > 0 (ValueError otherwise). Deterministic
    for a seed.
    """
    raise NotImplementedError
