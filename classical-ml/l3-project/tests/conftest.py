"""Fixtures: a small seeded synthetic churn dataset and the default `ColumnSpec`.
Tests never touch the network or real files."""

from __future__ import annotations

import pandas as pd
import pytest

from churn_scoring.models import ColumnSpec
from churn_scoring.synthetic import make_churn_frame


@pytest.fixture
def spec() -> ColumnSpec:
    return ColumnSpec()


@pytest.fixture
def churn_df() -> pd.DataFrame:
    """300 customers x 6 periods = 1800 rows, several rows per customer, seeded."""
    return make_churn_frame(n_customers=300, n_periods=6)


@pytest.fixture
def tiny_churn_df() -> pd.DataFrame:
    """40 customers x 4 periods, for fast structural tests."""
    return make_churn_frame(n_customers=40, n_periods=4, seed=7)
