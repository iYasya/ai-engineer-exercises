"""Constants, the column schema and the result dataclasses shared by all modules."""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

RANDOM_STATE = 42


class LeakageError(Exception):
    """Raised when train and validation/test data share groups, or the test period is not later."""


@dataclass(frozen=True)
class ColumnSpec:
    """Which column plays which role. The defaults match `synthetic.make_churn_frame`;
    replace them when you switch to a real dataset."""

    numeric: tuple[str, ...] = ("tenure_months", "monthly_charges", "support_tickets")
    categorical: tuple[str, ...] = ("contract", "payment_method")
    high_cardinality: tuple[str, ...] = ("zip_code",)
    id_like: tuple[str, ...] = ("account_number",)
    target: str = "churned"
    group: str = "customer_id"
    period: str = "period"

    @property
    def features(self) -> list[str]:
        """Every column the model sees: numeric + categorical + high_cardinality + id_like."""
        return [*self.numeric, *self.categorical, *self.high_cardinality, *self.id_like]


@dataclass(frozen=True)
class PeriodSplit:
    """Rows up to and including `cutoff` are development data; later rows are the holdout."""

    development: pd.DataFrame
    holdout: pd.DataFrame
    cutoff: int


@dataclass(frozen=True)
class CvResult:
    """Cross-validation scores of one model under one strategy."""

    strategy: str
    metric: str
    fold_scores: list[float]

    @property
    def mean(self) -> float:
        return float(np.mean(self.fold_scores))

    @property
    def std(self) -> float:
        return float(np.std(self.fold_scores))


@dataclass(frozen=True)
class ValidationRow:
    """One row of the README table scheme | ROC AUC."""

    scheme: str  # "KFold", "GroupKFold" or "held-out periods 10-12"
    roc_auc: float


@dataclass(frozen=True)
class MetricInterval:
    """A point estimate with a percentile bootstrap interval."""

    metric: str
    point: float
    low: float
    high: float
    confidence: float
    n_resamples: int


@dataclass(frozen=True)
class ModelComparison:
    """Challenger vs baseline on the same holdout, with intervals for both and for the
    paired difference (challenger minus baseline)."""

    metric: str
    baseline: MetricInterval
    challenger: MetricInterval
    difference: MetricInterval

    @property
    def challenger_is_better(self) -> bool:
        """True only when the whole difference interval is above zero."""
        return self.difference.low > 0


@dataclass(frozen=True)
class CalibrationReport:
    """Brier score and reliability curve points before and after calibration."""

    brier_before: float
    brier_after: float
    curve_before: tuple[np.ndarray, np.ndarray]  # (mean predicted, fraction positive) per bin
    curve_after: tuple[np.ndarray, np.ndarray]
    method: str


@dataclass(frozen=True)
class FeatureImportance:
    """Permutation importance of one input column (drop in `scoring` when it is shuffled)."""

    feature: str
    mean: float
    std: float


@dataclass(frozen=True)
class ImportanceReport:
    scoring: str
    n_repeats: int
    ranked: list[FeatureImportance] = field(default_factory=list)  # most important first

    def top(self, k: int) -> list[FeatureImportance]:
        return self.ranked[:k]
