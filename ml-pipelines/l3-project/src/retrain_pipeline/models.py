"""Plain data shapes shared by every step. Rows are dicts of raw values; features are floats."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from datetime import date, datetime
from enum import StrEnum
from typing import Protocol

RawRow = Mapping[str, object]
"""One raw record: must contain `entity_id`, `ingested_at`, `segment`, `label` (training only)."""

FeatureVector = tuple[float, ...]
"""Ordered numeric features; the order is defined by `features.FEATURE_NAMES`."""


@dataclass(frozen=True)
class DateRange:
    """Half-open range of ingestion dates: `start <= d < end`. `start < end` is required."""

    start: date
    end: date


@dataclass(frozen=True)
class FeatureParams:
    """Preprocessing state fitted on the training rows only (`features.fit_feature_params`) and
    shipped with the model, so batch scoring and the API reuse it instead of recomputing it."""

    numeric_fill: Mapping[str, float] = field(default_factory=dict)
    """Value used for a missing numeric field (e.g. the training median)."""
    vocabularies: Mapping[str, tuple[str, ...]] = field(default_factory=dict)
    """Known categories per categorical field, in a fixed order (one-hot / ordinal encoding)."""


class Model(Protocol):
    """A trained model. The learner may wrap scikit-learn or anything else behind this."""

    @property
    def feature_params(self) -> FeatureParams:
        """The preprocessing state this model was trained with."""
        ...

    def predict(self, features: Sequence[FeatureVector]) -> list[float]:
        """Return one score per feature vector, in order."""
        ...


@dataclass(frozen=True)
class SegmentMetric:
    segment: str
    metric: float
    n_rows: int


@dataclass(frozen=True)
class EvalReport:
    """Metrics of one model on the fixed eval set. Higher `overall` is better."""

    model_version: str
    overall: float
    by_segment: tuple[SegmentMetric, ...]


class StepStatus(StrEnum):
    DONE = "done"
    SKIPPED_CACHED = "skipped_cached"
    FAILED = "failed"


@dataclass(frozen=True)
class StepResult:
    step: str
    status: StepStatus
    input_hash: str
    output_ref: str | None = None
    detail: str = ""


@dataclass(frozen=True)
class GateReport:
    """Explicit outcome of the champion gate; always produced, also when the model is rejected."""

    passed: bool
    candidate: EvalReport
    champion: EvalReport | None
    regressions: tuple[SegmentMetric, ...] = ()
    reasons: tuple[str, ...] = ()


@dataclass(frozen=True)
class PipelineRun:
    run_id: str
    results: tuple[StepResult, ...]
    gate: GateReport | None
    registered_version: str | None
    finished_at: datetime | None = None
    errors: tuple[str, ...] = field(default=())


@dataclass(frozen=True)
class Prediction:
    entity_id: str
    score_date: date
    score: float
    model_version: str
