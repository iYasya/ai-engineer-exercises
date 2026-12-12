"""Seeded data generators and the drift scenario. Generators are working test infrastructure."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

import numpy as np
import pandas as pd

from model_monitor.models import LabelRecord, PredictionRecord
from model_monitor.store import MonitoringStore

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


MODEL_VERSIONS = ("v1", "v2")
SEED_START = datetime(2026, 1, 5, tzinfo=UTC)  # a Monday


def seed_predictions(
    store: MonitoringStore,
    n: int = 10_000,
    weeks: int = 8,
    label_share: float = 0.8,
    seed: int = 0,
) -> int:
    """Fill `store` with `n` predictions spread evenly over `weeks` weeks from `SEED_START`,
    split between the two `MODEL_VERSIONS` at random (so every version has rows in every week),
    with feature values from `make_frame` and a noisy score derived from the target. A
    `label_share` fraction of them also gets a label arriving 1-3 days later. Returns the number
    of labelled predictions. Deterministic for a seed; this is the 'script that feeds the
    service' for the seeded-generator option (the adult model would feed the same store)."""
    rng = np.random.default_rng(seed)
    frame = make_frame(n, seed=seed)
    span = timedelta(weeks=weeks)
    offsets = np.sort(rng.uniform(0, span.total_seconds(), n))
    versions = rng.choice(MODEL_VERSIONS, n)
    scores = np.clip(frame["target"].to_numpy() * 0.6 + rng.normal(0.2, 0.2, n), 0.0, 1.0)
    labelled = rng.random(n) < label_share
    delays = rng.integers(1, 4, n)
    for i in range(n):
        created = SEED_START + timedelta(seconds=float(offsets[i]))
        request_id = f"req-{i:06d}"
        store.insert_prediction(
            PredictionRecord(
                request_id=request_id,
                model_version=str(versions[i]),
                features={
                    "tenure_months": float(frame["tenure_months"].iloc[i]),
                    "monthly_spend": float(frame["monthly_spend"].iloc[i]),
                    "plan": str(frame["plan"].iloc[i]),
                },
                score=float(scores[i]),
                created_at=created,
            )
        )
        if labelled[i]:
            store.insert_label(
                LabelRecord(
                    request_id=request_id,
                    label=1 if frame["target"].iloc[i] else 0,
                    labelled_at=created + timedelta(days=int(delays[i])),
                )
            )
    return int(labelled.sum())


@dataclass(frozen=True)
class ScenarioOutcome:
    """What the simulated scenario produced: for the README write-up."""

    alert_days: tuple[str, ...]
    retrain_requests: int
    input_drift_detected_concept_drift: bool
    labelled_metric_dropped: bool


def run_drift_scenario(seed: int = 0) -> ScenarioOutcome:
    """Simulate 5 days: days 1-2 stable, drift from day 3 (`shift_std` on `monthly_spend`), the
    daily job run each day. Exactly one alert fires (PSI > 0.25 on a top feature on days 3, 4 and
    5, i.e. on day 5) and one retraining request is made. Separately run concept drift
    (`flip_rule=True`): input drift stays below the threshold while the labelled
    precision/recall drops. Uses `InMemoryStore`, the recording webhook and retrain fakes; no
    network."""
    raise NotImplementedError
