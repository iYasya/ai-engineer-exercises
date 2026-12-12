"""Step 2b: data quality checks in front of batch scoring (Pandera)."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import date

import pandas as pd
import pandera.pandas as pa

from model_monitor.models import FeatureSpec, QualityResult


class BatchRejectedError(Exception):
    """Raised by `require_clean` when the batch must not be scored."""

    def __init__(self, result: QualityResult) -> None:
        super().__init__("; ".join(result.failures))
        self.result = result


def build_schema(features: Sequence[FeatureSpec]) -> pa.DataFrameSchema:
    """Pandera schema from the specs: null rate <= `max_null_rate`, numeric ranges,
    allowed categories, lazy validation so all failures are reported at once."""
    raise NotImplementedError


def check_batch(day: date, batch: pd.DataFrame, schema: pa.DataFrameSchema) -> QualityResult:
    """Validate with `lazy=True` and return every failure as a readable string in
    `QualityResult.failures`; never raises for bad data."""
    raise NotImplementedError


def require_clean(result: QualityResult) -> None:
    """Raise `BatchRejectedError` when `result.passed` is false; scoring must not start."""
    raise NotImplementedError
