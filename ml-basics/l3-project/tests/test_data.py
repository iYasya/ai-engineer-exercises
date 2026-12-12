"""Fetching, loading and exploring the dataset."""

from __future__ import annotations

import pytest

TODO = "TODO: write this test"


def test_load_reviews_returns_text_and_label_columns() -> None:
    pytest.skip(TODO)


def test_load_reviews_raises_for_missing_file_and_missing_column() -> None:
    pytest.skip(TODO)


def test_explore_reports_class_balance_missing_values_and_length_stats() -> None:
    pytest.skip(TODO)


def test_explore_does_not_modify_the_frame() -> None:
    pytest.skip(TODO)


def test_fetch_dataset_is_idempotent_when_file_exists(tmp_path: object) -> None:
    """Pre-create the expected file under tmp_path; no download must be attempted."""
    pytest.skip(TODO)


@pytest.mark.live
def test_fetch_dataset_downloads_the_real_dataset(tmp_path: object) -> None:
    """Network test: run with `uv run pytest -m live`."""
    pytest.skip(TODO)
