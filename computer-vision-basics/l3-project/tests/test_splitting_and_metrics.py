"""Criterion 1: Pets split and test macro F1."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_val_is_stratified_by_breed_and_disjoint_from_trainval_rest() -> None:
    pytest.skip(TODO)


def test_official_test_split_is_untouched() -> None:
    pytest.skip(TODO)


def test_split_is_deterministic_for_a_seed() -> None:
    pytest.skip(TODO)


def test_split_rejects_bad_fraction_or_breed_with_one_photo() -> None:
    pytest.skip(TODO)


def test_macro_f1_matches_hand_computed_value_on_tiny_example() -> None:
    pytest.skip(TODO)


def test_macro_f1_counts_each_class_equally_despite_imbalance() -> None:
    pytest.skip(TODO)


def test_macro_f1_rejects_length_mismatch_and_empty_input() -> None:
    pytest.skip(TODO)


def test_train_classifier_reports_test_macro_f1_on_tiny_dataset() -> None:
    """Mark `heavy`: pretrained=False, 2 epochs on generated images."""
    pytest.skip(TODO)


def test_readme_reports_test_macro_f1_next_to_linear_probe_baseline() -> None:
    """Manual check: the README table has both real numbers."""
    pytest.skip(TODO)
