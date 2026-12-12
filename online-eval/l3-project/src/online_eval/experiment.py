"""Step 3: A/B test of two prompts. Assignment, sample size, SRM, and the readout."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from online_eval.models import Variant


def assign_variant(user_id: str, experiment: str, treatment_share: float = 0.5) -> Variant:
    """Deterministic: the same (user_id, experiment) always gives the same variant, across
    processes (do not use `hash()`; it is salted). Different experiments split users
    independently. `treatment_share` must be in (0, 1), else `ValueError`."""
    raise NotImplementedError


@dataclass(frozen=True)
class SrmResult:
    chi2: float
    p_value: float
    mismatch: bool


def check_srm(
    counts: Mapping[Variant, int], expected_share: float = 0.5, alpha: float = 0.001
) -> SrmResult:
    """Chi-square goodness-of-fit of the observed group sizes against the planned split.
    `mismatch` is True when `p_value < alpha`; a mismatch means the result must not be trusted.
    Raises `ValueError` on zero total traffic or a missing variant key."""
    raise NotImplementedError


def required_sample_size(
    baseline_rate: float, min_detectable_effect: float, alpha: float = 0.05, power: float = 0.8
) -> int:
    """Users needed per group for a two-sided two-proportion test (absolute effect on a rate).
    Reference value: baseline 0.08 -> 0.10 (effect 0.02), alpha 0.05, power 0.8 gives about 3,200
    users per group (statsmodels `NormalIndPower` with `proportion_effectsize`).
    Raises `ValueError` for rates outside (0, 1) or a non-positive effect."""
    raise NotImplementedError


@dataclass(frozen=True)
class ProportionComparison:
    control_rate: float
    treatment_rate: float
    diff: float
    ci_low: float
    ci_high: float
    p_value: float


def compare_proportions(
    control_successes: int,
    control_n: int,
    treatment_successes: int,
    treatment_n: int,
    confidence: float = 0.95,
) -> ProportionComparison:
    """Difference in rates (treatment - control) with a confidence interval and a two-sided
    p-value; the A/B conclusion uses it for the negative-feedback rate.
    Raises `ValueError` for an empty group or successes > n."""
    raise NotImplementedError
