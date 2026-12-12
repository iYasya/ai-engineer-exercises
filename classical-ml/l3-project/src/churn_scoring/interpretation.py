"""Model interpretation with permutation importance on input columns."""

from __future__ import annotations

import pandas as pd
from sklearn.pipeline import Pipeline

from churn_scoring.models import RANDOM_STATE, ColumnSpec, ImportanceReport


def permutation_report(
    pipeline: Pipeline,
    X_valid: pd.DataFrame,
    y_valid: pd.Series[int],
    spec: ColumnSpec,
    scoring: str = "roc_auc",
    n_repeats: int = 10,
    seed: int = RANDOM_STATE,
) -> ImportanceReport:
    """Permutation importance of every column in `spec.features` of the FITTED `pipeline`,
    computed on validation rows (never train), on the raw input columns (permute before the
    preprocessing, so one-hot columns of one feature are shuffled together). Returns them
    ranked, most important first (the README shows `report.top(10)` as a table). The ID-like
    `account_number` must come out near zero. Deterministic for a given `seed`."""
    raise NotImplementedError
