"""Splitting and cross-validation strategies that respect groups and time."""

from __future__ import annotations

from collections.abc import Iterator

import numpy as np
import pandas as pd
from sklearn.pipeline import Pipeline

from churn_scoring.models import ColumnSpec, CvResult, PeriodSplit


def split_by_period(df: pd.DataFrame, spec: ColumnSpec, holdout_periods: int) -> PeriodSplit:
    """Hold out the last `holdout_periods` distinct values of `spec.period` as the test set.

    `development` holds all earlier periods. Raises `ValueError` if `holdout_periods` is < 1 or
    leaves no development periods. Does not modify `df`; keeps the original row order.
    """
    raise NotImplementedError


def group_folds(
    df: pd.DataFrame, spec: ColumnSpec, n_splits: int
) -> Iterator[tuple[np.ndarray, np.ndarray]]:
    """Yield (train_idx, valid_idx) positions with `GroupKFold` on `spec.group`.

    Raises `LeakageError` if any customer appears on both sides of a fold, which makes the
    guarantee checkable by callers and tests.
    """
    raise NotImplementedError


def naive_folds(df: pd.DataFrame, n_splits: int) -> Iterator[tuple[np.ndarray, np.ndarray]]:
    """Yield (train_idx, valid_idx) with shuffled `KFold` (seeded), ignoring groups.
    This is the leaky comparison point for the README, not a strategy to ship."""
    raise NotImplementedError


def cross_validate(
    pipeline: Pipeline,
    df: pd.DataFrame,
    spec: ColumnSpec,
    folds: Iterator[tuple[np.ndarray, np.ndarray]],
    strategy: str,
    metric: str = "roc_auc",
) -> CvResult:
    """Fit a fresh clone of `pipeline` on each fold's train rows and score `metric` (a sklearn
    scorer name) on its validation rows. Fitting the preprocessing inside each fold is the
    point: never fit encoders or imputers on the validation rows. Does not modify `pipeline`."""
    raise NotImplementedError
