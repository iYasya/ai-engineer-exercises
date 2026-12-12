"""Probability calibration: Brier score, reliability curves, a plot saved to disk."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import numpy.typing as npt
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.pipeline import Pipeline

from churn_scoring.models import CalibrationReport, ColumnSpec


def calibrate(
    pipeline: Pipeline,
    X_calib: pd.DataFrame,
    y_calib: pd.Series[int],
    method: str = "isotonic",
) -> CalibratedClassifierCV:
    """Calibrate an ALREADY FITTED `pipeline` on rows it was not trained on (`FrozenEstimator`
    with `CalibratedClassifierCV`). `method` is "isotonic" or "sigmoid"; anything else raises
    `ValueError`. The returned object must expose `predict_proba` on raw rows and be savable
    with joblib."""
    raise NotImplementedError


def calibration_report(
    y_true: npt.NDArray[np.int_],
    proba_before: npt.NDArray[np.float64],
    proba_after: npt.NDArray[np.float64],
    method: str,
    n_bins: int = 10,
) -> CalibrationReport:
    """Brier score and `calibration_curve` points (quantile bins) for both probability arrays.
    Evaluate on held-out rows, never on the rows used to fit the calibrator."""
    raise NotImplementedError


def plot_calibration(report: CalibrationReport, path: Path) -> Path:
    """Save a reliability diagram (before vs after, plus the diagonal) as an image at `path`
    using a non-interactive matplotlib backend, create parent dirs, and return `path`."""
    raise NotImplementedError


def temporal_calibration_split(
    df: pd.DataFrame, spec: ColumnSpec, calibration_periods: int
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Split development data into (fit, calibration) by period: the last `calibration_periods`
    periods are for the calibrator, earlier ones for training the model. Raises `ValueError`
    when either side would be empty."""
    raise NotImplementedError
