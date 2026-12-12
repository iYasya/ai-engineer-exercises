"""Seeded data generators and the drift scenario. Generators are working test infrastructure."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

FEATURES = ("tenure_months", "monthly_spend", "plan")
PLANS = ("basic", "plus", "pro")


def make_frame(n: int, seed: int, shift_std: float = 0.0, flip_rule: bool = False) -> pd.DataFrame:
    """Synthetic churn-like data. `shift_std` shifts `monthly_spend` by that many standard
    deviations (data drift). `flip_rule=True` inverts the target rule while features keep the
    same distribution (concept drift). Columns: FEATURES plus `target` (0/1)."""
    rng = np.random.default_rng(seed)
    spend = rng.normal(100.0, 20.0, n) + shift_std * 20.0
    tenure = rng.integers(1, 60, n).astype(float)
    plan = rng.choice(PLANS, n)
    base = (spend > 100.0) ^ (tenure < 12)
    target = (~base if flip_rule else base).astype(int)
    return pd.DataFrame(
        {"tenure_months": tenure, "monthly_spend": spend, "plan": plan, "target": target}
    )


@dataclass(frozen=True)
class ScenarioOutcome:
    """What the simulated scenario produced: for the README write-up."""

    alert_days: tuple[str, ...]
    retrain_requests: int
    input_drift_detected_concept_drift: bool
    labelled_metric_dropped: bool


def run_drift_scenario(seed: int = 0) -> ScenarioOutcome:
    """Log a stable period, then a data-drift period: PSI alert fires after three days and
    retraining is requested. Separately run concept drift: input drift stays below the
    threshold while the labelled precision/recall drops. Uses `InMemoryStore`, the recording
    webhook and recorder fakes; no network."""
    raise NotImplementedError
