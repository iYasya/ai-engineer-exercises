"""Shared constants and result containers."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import pandas as pd

TEXT_COLUMN = "text"
LABEL_COLUMN = "label"
RANDOM_STATE = 42
NEGATIVE_LABEL = "negative"  # rating <= 2; the class the table columns `*_negative` refer to
POSITIVE_LABEL = "positive"  # rating >= 4; rating 3 is dropped


class LeakageError(ValueError):
    """Raised when train and test share data they must not share."""


@dataclass(frozen=True)
class CleaningReport:
    """How many rows each cleaning step removed (all counts are rows, not texts)."""

    rows_in: int
    rows_out: int
    empty_removed: int
    too_short_removed: int
    duplicates_removed: int
    html_stripped: int  # rows whose text changed because markup was removed


@dataclass(frozen=True)
class Split:
    """A stratified train/test split. Indexes are reset on both frames."""

    train: pd.DataFrame
    test: pd.DataFrame


@dataclass(frozen=True)
class TuningResult:
    """Outcome of cross-validated tuning, computed on the train set only."""

    best_params: dict[str, Any]
    best_cv_score: float
    scoring: str
    cv_results: pd.DataFrame
    best_estimator: Any  # fitted sklearn Pipeline, refit on the whole train set


@dataclass(frozen=True)
class ClassMetrics:
    precision: float
    recall: float
    f1: float
    support: int


@dataclass(frozen=True)
class EvaluationReport:
    """Held-out metrics of one model. `labels` fixes the order of the confusion matrix axes."""

    labels: list[str]
    per_class: dict[str, ClassMetrics]
    macro_f1: float
    accuracy: float
    confusion_matrix: list[list[int]]  # rows = true label, columns = predicted label


@dataclass(frozen=True)
class BaselineComparison:
    model: EvaluationReport
    baseline: EvaluationReport
    baseline_strategy: str
    notes: list[str] = field(default_factory=list)
