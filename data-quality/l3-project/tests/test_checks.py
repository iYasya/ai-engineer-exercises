"""Test plan: replace each `pytest.skip` with a real test (uses `good_rows` / `dirty_rows`)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_schema_reports_missing_column_wrong_type_and_null_separately() -> None:
    pytest.skip(TODO)


def test_schema_rejects_language_outside_allowed_list() -> None:
    pytest.skip(TODO)


def test_unique_fails_every_row_of_a_duplicated_key() -> None:
    pytest.skip(TODO)


def test_unique_does_not_treat_null_keys_as_duplicates() -> None:
    pytest.skip(TODO)


def test_freshness_fails_when_newest_row_is_older_than_limit() -> None:
    pytest.skip(TODO)


def test_freshness_fails_row_with_timestamp_in_the_future() -> None:
    pytest.skip(TODO)


def test_volume_fails_on_drop_over_30_percent_of_median() -> None:
    pytest.skip(TODO)


def test_volume_passes_on_growth_and_with_short_history() -> None:
    pytest.skip(TODO)


def test_text_quality_reports_each_filter_separately() -> None:
    """Short text, junk characters, repeated lines and wrong language are different reasons."""
    pytest.skip(TODO)


def test_text_quality_false_positive_sample_is_documented() -> None:
    """Pick 10 short but legitimate texts and show what the thresholds do to them."""
    pytest.skip(TODO)
