"""Collecting and exporting misclassified test reviews."""

from __future__ import annotations

import pytest

TODO = "TODO: write this test"


def test_collect_errors_returns_only_misclassified_rows() -> None:
    pytest.skip(TODO)


def test_collect_errors_has_the_documented_columns() -> None:
    """Exactly `text, true, predicted, probability, cause`, in this order; `cause` is empty."""
    pytest.skip(TODO)


def test_collect_errors_sorts_confident_mistakes_first() -> None:
    pytest.skip(TODO)


def test_collect_errors_raises_when_fewer_than_min_errors() -> None:
    """Use a stub model that makes 5 mistakes and min_errors=20."""
    pytest.skip(TODO)


def test_collect_errors_probability_is_nan_without_predict_proba() -> None:
    pytest.skip(TODO)


def test_export_errors_csv_round_trips_and_creates_parent_folders(tmp_path: object) -> None:
    pytest.skip(TODO)
