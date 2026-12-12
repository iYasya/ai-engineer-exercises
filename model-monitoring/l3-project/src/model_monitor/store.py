"""Persistence behind a Protocol. `InMemoryStore` is a working fake (test infrastructure);
`PostgresStore` is the real implementation you write (marker `integration`)."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import date, datetime
from typing import Protocol

from model_monitor.models import (
    Alert,
    DriftMetric,
    LabelRecord,
    PerformanceMetric,
    PredictionRecord,
    QualityResult,
)


class MonitoringStore(Protocol):
    def insert_prediction(self, record: PredictionRecord) -> None:
        """Insert; a repeated `request_id` raises `DuplicateRequestError`."""
        ...

    def insert_label(self, label: LabelRecord) -> None:
        """Insert; a label for an unknown `request_id` raises `UnknownRequestError`;
        a second label for the same request keeps the first and is ignored."""
        ...

    def predictions_between(
        self, start: datetime, end: datetime, model_version: str | None = None
    ) -> Sequence[PredictionRecord]:
        """Predictions with `start <= created_at < end`, ordered by `created_at`."""
        ...

    def labelled_between(
        self, start: datetime, end: datetime, model_version: str | None = None
    ) -> Sequence[tuple[PredictionRecord, LabelRecord]]:
        """Predictions in the window that already have a label (inner join)."""
        ...

    def save_drift(self, metrics: Sequence[DriftMetric]) -> None:
        """Upsert by (day, model_version, feature, metric): rerunning a day is idempotent."""
        ...

    def save_quality(self, model_version: str, result: QualityResult) -> None:
        """Upsert by (model_version, day): rerunning a day replaces that day's result."""
        ...

    def save_performance(self, metrics: Sequence[PerformanceMetric]) -> None:
        """Upsert by (week_start, model_version)."""
        ...

    def save_alert(self, alert: Alert) -> None: ...

    def quality_history(self, model_version: str) -> Sequence[QualityResult]:
        """Stored quality results of one model version, ordered by day ascending."""
        ...

    def performance_history(self, model_version: str) -> Sequence[PerformanceMetric]:
        """Stored weekly metrics of one model version, ordered by week ascending."""
        ...

    def drift_history(self, model_version: str, feature: str, metric: str) -> Sequence[DriftMetric]:
        """Stored values ordered by day ascending."""
        ...

    def alerts(self) -> Sequence[Alert]: ...


class DuplicateRequestError(Exception):
    """A prediction with this `request_id` is already stored."""


class UnknownRequestError(Exception):
    """A label refers to a `request_id` that has no logged prediction."""


class InMemoryStore:
    """Working fake. Not thread-safe; enough for unit tests and the simulated scenario."""

    def __init__(self) -> None:
        self._predictions: dict[str, PredictionRecord] = {}
        self._labels: dict[str, LabelRecord] = {}
        self._drift: dict[tuple[date, str, str, str], DriftMetric] = {}
        self._quality: dict[tuple[str, date], QualityResult] = {}
        self._performance: dict[tuple[date, str], PerformanceMetric] = {}
        self._alerts: list[Alert] = []

    def insert_prediction(self, record: PredictionRecord) -> None:
        if record.request_id in self._predictions:
            raise DuplicateRequestError(record.request_id)
        self._predictions[record.request_id] = record

    def insert_label(self, label: LabelRecord) -> None:
        if label.request_id not in self._predictions:
            raise UnknownRequestError(label.request_id)
        self._labels.setdefault(label.request_id, label)

    def predictions_between(
        self, start: datetime, end: datetime, model_version: str | None = None
    ) -> Sequence[PredictionRecord]:
        rows = [
            p
            for p in self._predictions.values()
            if start <= p.created_at < end and model_version in (None, p.model_version)
        ]
        return sorted(rows, key=lambda p: p.created_at)

    def labelled_between(
        self, start: datetime, end: datetime, model_version: str | None = None
    ) -> Sequence[tuple[PredictionRecord, LabelRecord]]:
        return [
            (p, self._labels[p.request_id])
            for p in self.predictions_between(start, end, model_version)
            if p.request_id in self._labels
        ]

    def save_drift(self, metrics: Sequence[DriftMetric]) -> None:
        for m in metrics:
            self._drift[(m.day, m.model_version, m.feature, m.metric)] = m

    def save_quality(self, model_version: str, result: QualityResult) -> None:
        self._quality[(model_version, result.day)] = result

    def save_performance(self, metrics: Sequence[PerformanceMetric]) -> None:
        for m in metrics:
            self._performance[(m.week_start, m.model_version)] = m

    def save_alert(self, alert: Alert) -> None:
        self._alerts.append(alert)

    def quality_history(self, model_version: str) -> Sequence[QualityResult]:
        rows = [r for (version, _), r in self._quality.items() if version == model_version]
        return sorted(rows, key=lambda r: r.day)

    def performance_history(self, model_version: str) -> Sequence[PerformanceMetric]:
        rows = [m for m in self._performance.values() if m.model_version == model_version]
        return sorted(rows, key=lambda m: m.week_start)

    def drift_history(self, model_version: str, feature: str, metric: str) -> Sequence[DriftMetric]:
        rows = [
            m
            for m in self._drift.values()
            if (m.model_version, m.feature, m.metric) == (model_version, feature, metric)
        ]
        return sorted(rows, key=lambda m: m.day)

    def alerts(self) -> Sequence[Alert]:
        return list(self._alerts)


class PostgresStore:
    """`MonitoringStore` over PostgreSQL via psycopg 3, using the DDL in `sql/schema.sql`.

    Takes a DSN; never connects in `__init__`. Implement every `MonitoringStore` method."""

    def __init__(self, dsn: str) -> None:
        raise NotImplementedError
