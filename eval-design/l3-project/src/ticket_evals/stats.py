"""Eval statistics, stdlib only. Every random function takes a seed so tests are deterministic."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class Interval:
    estimate: float
    low: float
    high: float
    n: int


@dataclass(frozen=True)
class PairedResult:
    mean_diff: float  # mean(b) - mean(a) over the same cases
    ci: Interval  # bootstrap CI of the paired difference
    p_value: float
    significant: bool  # at `alpha`


def bootstrap_ci(
    scores: Sequence[float], confidence: float = 0.95, n_resamples: int = 10_000, seed: int = 0
) -> Interval:
    """Percentile bootstrap CI of the mean of per-case scores.

    Resamples cases with replacement. Raises `ValueError` for empty input or `confidence` not in
    (0, 1). A single case or all-equal scores give a zero-width interval (say so in the report:
    tiny samples are not "certain").
    """
    raise NotImplementedError


def paired_bootstrap(
    a: Sequence[float],
    b: Sequence[float],
    alpha: float = 0.05,
    n_resamples: int = 10_000,
    seed: int = 0,
) -> PairedResult:
    """Paired comparison of version `a` against `b` on the SAME cases (index-aligned).

    Bootstrap the per-case difference `b[i] - a[i]`; the p-value is two-sided. Raises
    `ValueError` when lengths differ or inputs are empty.
    """
    raise NotImplementedError


def mcnemar_exact(a_correct: Sequence[bool], b_correct: Sequence[bool]) -> float:
    """Two-sided exact McNemar p-value for binary correctness on the same cases: only cases where
    exactly one version is right count. Returns 1.0 when there are no discordant cases."""
    raise NotImplementedError


def cohens_kappa(labels_a: Sequence[str], labels_b: Sequence[str]) -> float:
    """Cohen's kappa between two annotators over the same items.

    Raises `ValueError` on different lengths or empty input. When expected agreement is 1.0
    (both always use the same single label) return 1.0 if they agree, since kappa is undefined.
    """
    raise NotImplementedError


def required_sample_size(p: float = 0.8, margin: float = 0.05, confidence: float = 0.95) -> int:
    """Cases needed so a normal-approximation CI of an accuracy near `p` is within +-`margin`."""
    raise NotImplementedError
