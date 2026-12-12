"""Shared data types. Plain dataclasses and pydantic models, no behaviour."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from typing import Any, Literal

from pydantic import AwareDatetime, BaseModel, Field

FeatureKind = Literal["numeric", "categorical"]


class PredictionRecord(BaseModel):
    """One logged prediction. `request_id` is unique; `features` is stored as JSONB."""

    request_id: str
    model_version: str
    features: dict[str, Any]
    score: float = Field(ge=0.0, le=1.0)
    created_at: AwareDatetime  # UTC; naive datetimes are rejected


class LabelRecord(BaseModel):
    """A delayed ground-truth label for a past prediction (binary: 0 or 1)."""

    request_id: str
    label: Literal[0, 1]
    labelled_at: AwareDatetime


@dataclass(frozen=True)
class FeatureSpec:
    """Monitored feature: its kind and the quality rules the schema must enforce."""

    name: str
    kind: FeatureKind
    max_null_rate: float = 0.0
    min_value: float | None = None
    max_value: float | None = None
    allowed_values: frozenset[str] | None = None


@dataclass(frozen=True)
class DriftMetric:
    """One drift measurement of one feature for one model version on one day."""

    day: date
    model_version: str
    feature: str
    metric: Literal["psi", "ks_statistic", "ks_pvalue"]
    value: float


@dataclass(frozen=True)
class QualityResult:
    """Outcome of the data quality checks of one batch (no exception is raised for this type)."""

    day: date
    passed: bool
    failures: tuple[str, ...] = ()


@dataclass(frozen=True)
class PerformanceMetric:
    """Precision and recall of one model version in one ISO week, labelled rows only."""

    week_start: date
    model_version: str
    precision: float | None
    recall: float | None
    labelled_count: int


@dataclass(frozen=True)
class Alert:
    """A fired alert: which rule, which feature/model version, when and why."""

    rule: str
    model_version: str
    feature: str
    day: date
    message: str
    context: dict[str, Any] = field(default_factory=dict)
