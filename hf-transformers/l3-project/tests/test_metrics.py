"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_macro_f1_perfect_predictions_is_one() -> None:
    pytest.skip(TODO)


def test_macro_f1_weights_classes_equally_on_imbalance() -> None:
    pytest.skip(TODO)


def test_macro_f1_class_absent_from_data_counts_as_zero() -> None:
    pytest.skip(TODO)


def test_macro_f1_length_mismatch_raises() -> None:
    pytest.skip(TODO)


def test_compute_metrics_takes_argmax_of_logits() -> None:
    pytest.skip(TODO)
