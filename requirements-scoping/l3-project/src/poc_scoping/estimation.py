"""Three-point (PERT) estimation and aggregation into a range."""

from __future__ import annotations

from poc_scoping.models import EstimateRange, ThreePointEstimate


def expected_and_stdev(estimate: ThreePointEstimate) -> tuple[float, float]:
    """PERT mean `(o + 4m + p) / 6` and standard deviation `(p - o) / 6` of one task.

    Raises `ValueError` unless `optimistic <= most_likely <= pessimistic` and all are >= 0.
    """
    raise NotImplementedError


def aggregate(estimates: list[ThreePointEstimate], z: float) -> EstimateRange:
    """Sum task means; combine variances assuming independent tasks; return mean +- `z` sigma.

    `z` is an explicit input (the learner picks and justifies the confidence level; the project
    asks for E ± 2σ, i.e. `z=2`, for the POC and for production).
    `low` is clamped at 0. Raises `ValueError` for an empty list or negative `z`.
    """
    raise NotImplementedError
