"""Step 2: the daily monitoring job tying drift, quality and performance together."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import pandas as pd

from model_monitor.alerts import AlertService
from model_monitor.models import Alert, DriftMetric, FeatureSpec, PerformanceMetric, QualityResult
from model_monitor.store import MonitoringStore


@dataclass(frozen=True)
class JobConfig:
    features: Sequence[FeatureSpec]
    importances: dict[str, float]
    top_k: int = 5
    threshold: float = 0.5
    window_days: int = 7


def load_job_config(path: Path) -> JobConfig:
    """Read a JSON file (stdlib `json`) with `features` (a list of `FeatureSpec` fields;
    `allowed_values` as a list), `importances` (feature -> importance) and the optional
    `top_k`, `threshold`, `window_days`. Raises `FileNotFoundError` for a missing file and
    `ValueError` for an unknown key, a wrong type or an importance for an unspecified feature."""
    raise NotImplementedError


@dataclass(frozen=True)
class JobResult:
    quality: QualityResult
    drift: Sequence[DriftMetric]
    performance: Sequence[PerformanceMetric]
    alerts: Sequence[Alert]


def frame_from_predictions(
    store: MonitoringStore, day: date, window_days: int, model_version: str
) -> pd.DataFrame:
    """Flatten logged `features` of `model_version` into columns for the `window_days` UTC days
    ending at `day` (from 00:00 UTC of the first day to 00:00 UTC of the day after `day`, as
    aware datetimes); an empty window gives an empty frame with no error."""
    raise NotImplementedError


class DailyJob:
    def __init__(
        self,
        store: MonitoringStore,
        alerts: AlertService,
        reference: pd.DataFrame,
        config: JobConfig,
    ) -> None:
        self.store = store
        self.alerts = alerts
        self.reference = reference
        self.config = config

    def run(self, day: date, model_version: str) -> JobResult:
        """Per model version: quality check first (a failed check is saved and stops the job
        before drift is computed), drift for the top features, performance on the labelled
        part, everything saved, then alerts evaluated. Rerunning the same day does not
        duplicate rows or alerts."""
        raise NotImplementedError


def main(argv: Sequence[str] | None = None) -> int:
    """Scheduled entry point (see `ci/daily-monitoring.yml`):
    `python -m model_monitor.job --day YYYY-MM-DD --model-version V --reference ref.csv
    --config monitoring.json` (the config through `load_job_config`).

    Reads `DATABASE_URL`, `ALERT_WEBHOOK_URL` and `RETRAIN_COMMAND` from the environment, builds
    `PostgresStore`, `HttpWebhookSender` and `CommandRetrainTrigger`, runs `DailyJob.run` and
    prints a one-line summary. Exit code 0 on success (also when alerts fired), 1 when the
    quality check failed, 2 for bad arguments, a bad config file or missing environment
    variables."""
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
