"""Collect and export misclassified test reviews for manual reading.

The grouping by cause and the 3-5 conclusions are a README deliverable, not code.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

MIN_ERRORS = 20


def collect_errors(model: Any, test: pd.DataFrame, min_errors: int = MIN_ERRORS) -> pd.DataFrame:
    """Return the test rows the fitted `model` got wrong.

    Columns, in this order: `text`, `true`, `predicted`, `probability` (of the predicted class
    when the model has `predict_proba`, else NaN) and `cause` (empty string: you fill it in by
    hand while reading, then group the rows by it in the README). Sorted by descending
    probability so confident mistakes come first. Returns all errors if there are at least
    `min_errors`; otherwise raises `ValueError` saying how many there were.
    """
    raise NotImplementedError


def export_errors(errors: pd.DataFrame, path: Path) -> Path:
    """Write `errors` to CSV at `path` (creating parent folders) and return `path`.

    The file must round-trip: reading it back gives the same rows and columns.
    """
    raise NotImplementedError
