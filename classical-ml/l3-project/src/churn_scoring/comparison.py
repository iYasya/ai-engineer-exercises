"""Model vs baseline on the held-out period, with bootstrap intervals."""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
import numpy.typing as npt

from churn_scoring.models import RANDOM_STATE, MetricInterval, ModelComparison

# (y_true, y_score) -> metric, e.g. `sklearn.metrics.roc_auc_score`.
MetricFn = Callable[[npt.NDArray[np.int_], npt.NDArray[np.float64]], float]


def bootstrap_interval(
    y_true: npt.NDArray[np.int_],
    y_score: npt.NDArray[np.float64],
    metric: MetricFn,
    metric_name: str,
    n_resamples: int = 1000,
    confidence: float = 0.95,
    seed: int = RANDOM_STATE,
) -> MetricInterval:
    """Percentile bootstrap: resample rows with replacement `n_resamples` times, skipping a
    resample in which only one class appears. `point` is the metric on the full sample.

    Deterministic for a given `seed`. Raises `ValueError` if the inputs differ in length, are
    empty, or `confidence` is not in (0, 1).
    """
    raise NotImplementedError


def compare_models(
    y_true: npt.NDArray[np.int_],
    baseline_score: npt.NDArray[np.float64],
    challenger_score: npt.NDArray[np.float64],
    metric: MetricFn,
    metric_name: str,
    n_resamples: int = 1000,
    confidence: float = 0.95,
    seed: int = RANDOM_STATE,
) -> ModelComparison:
    """Bootstrap both models and their difference on the SAME resampled rows (paired), so the
    difference interval is meaningful. Same validation and determinism as `bootstrap_interval`."""
    raise NotImplementedError
