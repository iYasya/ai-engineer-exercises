"""Getting a tabular churn/credit dataset into pandas. Tests never read a real file."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from churn_scoring.models import ColumnSpec


def load_dataset(path: Path, spec: ColumnSpec) -> pd.DataFrame:
    """Read a CSV into a DataFrame that has every column named in `spec`.

    Raises `FileNotFoundError` if `path` is missing and `ValueError` listing the absent columns
    if the schema does not match. Missing values are kept as they are: the pipeline imputes.
    Does not shuffle or sort.
    """
    raise NotImplementedError
