"""Cleaning: markup, empty and short texts, duplicates."""

from __future__ import annotations

import pytest

TODO = "TODO: write this test"


def test_strip_html_removes_tags_and_decodes_entities() -> None:
    pytest.skip(TODO)


def test_strip_html_collapses_whitespace() -> None:
    pytest.skip(TODO)


def test_clean_reviews_drops_empty_and_missing_texts() -> None:
    pytest.skip(TODO)


def test_clean_reviews_drops_texts_shorter_than_min_chars_after_stripping() -> None:
    """A text that is long only because of its tags must count as short."""
    pytest.skip(TODO)


def test_clean_reviews_drops_exact_and_case_space_duplicates() -> None:
    pytest.skip(TODO)


def test_clean_reviews_handles_duplicates_with_conflicting_labels_as_documented() -> None:
    pytest.skip(TODO)


def test_format_cleaning_report_prints_rows_removed_per_reason() -> None:
    """The text names empty, too short and duplicates with the same counts as the report."""
    pytest.skip(TODO)


def test_clean_reviews_report_counts_add_up_to_rows_in_minus_rows_out() -> None:
    pytest.skip(TODO)


def test_clean_reviews_does_not_mutate_input_and_resets_index() -> None:
    pytest.skip(TODO)


def test_clean_reviews_raises_when_a_required_column_is_missing() -> None:
    pytest.skip(TODO)
