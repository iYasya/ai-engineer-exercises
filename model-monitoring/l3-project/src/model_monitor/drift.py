"""Step 2a: drift statistics. Pure functions over arrays, no I/O."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date

import numpy as np
import numpy.typing as npt
import pandas as pd

from model_monitor.models import DriftMetric, FeatureSpec

FloatArray = npt.NDArray[np.float64]


def psi_numeric(reference: FloatArray, current: FloatArray, bins: int = 10) -> float:
    """PSI of a numeric feature. Bin edges are the quantiles of `reference` (not of `current`),
    outer edges are -inf/+inf, so out-of-range current values land in the end bins. Empty bins
    are smoothed with a small epsilon so the log never sees zero. Duplicate quantile edges
    (ties) are collapsed. Raises `ValueError` on empty input or NaN. Identical samples give 0."""
    raise NotImplementedError


def psi_categorical(reference: Sequence[str], current: Sequence[str]) -> float:
    """PSI over category frequencies. A category seen in only one sample is kept with
    epsilon-smoothed frequency in the other. Raises `ValueError` on empty input."""
    raise NotImplementedError


@dataclass(frozen=True)
class KsResult:
    statistic: float
    pvalue: float


def ks_test(reference: FloatArray, current: FloatArray) -> KsResult:
    """Two-sample Kolmogorov-Smirnov via `scipy.stats.ks_2samp`. Document in the docstring you
    write why a tiny p-value on a huge sample does not imply a material shift."""
    raise NotImplementedError


def compute_drift(
    day: date,
    model_version: str,
    reference: pd.DataFrame,
    current: pd.DataFrame,
    features: Sequence[FeatureSpec],
) -> list[DriftMetric]:
    """PSI per feature (numeric and categorical) plus KS statistic and p-value for numeric
    ones, reference vs current. Raises `KeyError` when a spec'd column is missing."""
    raise NotImplementedError


def top_features(importances: dict[str, float], k: int = 5) -> list[str]:
    """The `k` most important feature names, ties broken by name for determinism."""
    raise NotImplementedError
