"""Criterion 1: seller-level split and test macro F1."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_split_keeps_every_seller_in_exactly_one_part() -> None:
    pytest.skip(TODO)


def test_split_is_deterministic_for_a_seed_and_independent_of_input_order() -> None:
    pytest.skip(TODO)


def test_split_fractions_are_of_sellers_not_photos() -> None:
    pytest.skip(TODO)


def test_split_rejects_bad_fractions_or_too_few_sellers() -> None:
    pytest.skip(TODO)


def test_assert_no_seller_leakage_names_the_leaking_seller() -> None:
    pytest.skip(TODO)


def test_macro_f1_matches_hand_computed_value_on_tiny_example() -> None:
    pytest.skip(TODO)


def test_macro_f1_counts_each_class_equally_despite_imbalance() -> None:
    pytest.skip(TODO)


def test_macro_f1_rejects_length_mismatch_and_empty_input() -> None:
    pytest.skip(TODO)


def test_train_classifier_rejects_leaking_split() -> None:
    """Heavy-free: the leak check must fire before any torch import."""
    pytest.skip(TODO)


def test_train_classifier_reports_test_macro_f1_on_tiny_dataset() -> None:
    """Mark `heavy`: pretrained=False, 2 epochs on generated images."""
    pytest.skip(TODO)


def test_readme_reports_test_macro_f1() -> None:
    """Manual check: the README table has the real number."""
    pytest.skip(TODO)
