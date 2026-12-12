"""Stratified split and the leakage guard."""

from __future__ import annotations

import pytest

TODO = "TODO: write this test"


def test_split_is_deterministic_for_a_fixed_random_state() -> None:
    pytest.skip(TODO)


def test_split_keeps_class_proportions_in_train_and_test() -> None:
    pytest.skip(TODO)


def test_split_loses_and_duplicates_no_rows() -> None:
    pytest.skip(TODO)


def test_split_raises_when_a_class_is_too_small_to_stratify() -> None:
    pytest.skip(TODO)


def test_no_identical_text_in_both_train_and_test_after_clean_then_split() -> None:
    """LEAKAGE GUARD: run clean_reviews on `raw_reviews`, split, and check that the set of
    normalised train texts and test texts is disjoint. Also prove the guard is not vacuous:
    splitting the *uncleaned* raw data does produce an overlap for some seed."""
    pytest.skip(TODO)


def test_assert_no_overlap_raises_leakage_error_on_shared_text() -> None:
    pytest.skip(TODO)


def test_assert_no_overlap_catches_case_and_whitespace_variants() -> None:
    pytest.skip(TODO)
