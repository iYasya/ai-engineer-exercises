"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_cer_identical_strings_is_zero() -> None:
    pytest.skip(TODO)


def test_cer_counts_substitution_insertion_deletion() -> None:
    pytest.skip(TODO)


def test_cer_empty_reference_cases() -> None:
    pytest.skip(TODO)


def test_cer_normalisation_is_documented_and_applied() -> None:
    pytest.skip(TODO)


def test_table_accuracy_perfect_table_is_one() -> None:
    pytest.skip(TODO)


def test_table_accuracy_missing_row_lowers_score() -> None:
    pytest.skip(TODO)


def test_table_accuracy_merged_cells_follow_the_repeat_convention() -> None:
    """Merged cells are repeated in every cell they cover."""
    pytest.skip(TODO)


def test_reading_order_identical_is_zero() -> None:
    pytest.skip(TODO)


def test_reading_order_swapped_columns_counts_inversions() -> None:
    pytest.skip(TODO)


def test_reading_order_ignores_missing_blocks() -> None:
    pytest.skip(TODO)


def test_reading_order_duplicate_expected_raises() -> None:
    pytest.skip(TODO)
