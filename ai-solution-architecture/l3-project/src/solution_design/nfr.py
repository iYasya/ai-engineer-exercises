"""Measurable NFRs: each one has a metric, a threshold and a way to verify it."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class Metric(StrEnum):
    LATENCY_P95_MS = "latency_p95_ms"
    AVAILABILITY_PCT = "availability_pct"
    PEAK_TPM = "peak_tpm"
    PEAK_RPM = "peak_rpm"
    RTO_MINUTES = "rto_minutes"
    RPO_MINUTES = "rpo_minutes"
    MONTHLY_COST_USD = "monthly_cost_usd"
    RESIDENCY_VIOLATIONS = "residency_violations"
    """Data stores, model endpoints or log sinks outside the allowed regions; AT_MOST 0,
    verified by an IaC/resource-inventory scan."""


class Comparison(StrEnum):
    AT_MOST = "at_most"
    AT_LEAST = "at_least"


@dataclass(frozen=True)
class Nfr:
    """One measurable NFR scenario.

    `verification` says how it is checked (for example "load test, 50 concurrent users, 10 min",
    "cost model at 3x load", "design review against the region list"). An NFR without a
    verification method is invalid.
    """

    id: str
    metric: Metric
    comparison: Comparison
    threshold: float
    verification: str


@dataclass(frozen=True)
class NfrResult:
    nfr: Nfr
    measured: float | None
    passed: bool
    reason: str


def evaluate_nfr(nfr: Nfr, measured: float | None) -> NfrResult:
    """Compare one measurement with its NFR.

    `AT_MOST` passes when measured <= threshold, `AT_LEAST` when measured >= threshold (the
    boundary passes). `measured=None` means "not verified yet": passed is False and the reason
    says so; it is never a pass. Raises `ValueError` for an empty `verification` or a negative
    threshold.
    """
    raise NotImplementedError


def evaluate_all(nfrs: list[Nfr], measurements: dict[Metric, float]) -> list[NfrResult]:
    """Evaluate every NFR against `measurements` (keyed by metric), in input order.

    A metric missing from `measurements` yields a not-verified result, not an exception.
    Raises `ValueError` when two NFRs share an id.
    """
    raise NotImplementedError
