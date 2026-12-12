"""Step 2c: metrics on the labelled part. SQL in `sql/weekly_metrics.sql` is the main
implementation; this Python version is the oracle used to cross-check it."""

from __future__ import annotations

from collections.abc import Sequence

from model_monitor.models import LabelRecord, PerformanceMetric, PredictionRecord


def weekly_precision_recall(
    rows: Sequence[tuple[PredictionRecord, LabelRecord]], threshold: float
) -> list[PerformanceMetric]:
    """Group by (ISO week start of `created_at`, model_version); a prediction is positive when
    `score >= threshold`. precision = TP/(TP+FP), recall = TP/(TP+FN); a zero denominator gives
    `None`, not 0. Only labelled rows are counted. Sorted by week then model version."""
    raise NotImplementedError
