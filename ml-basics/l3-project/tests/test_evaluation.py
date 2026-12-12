"""Held-out metrics and the baseline comparison."""

from __future__ import annotations

import pytest

TODO = "TODO: write this test"


def test_evaluate_matches_sklearn_metrics_on_a_hand_checked_example() -> None:
    """Use a stub model with fixed predictions so every number can be computed by hand."""
    pytest.skip(TODO)


def test_evaluate_confusion_matrix_rows_are_true_and_columns_predicted() -> None:
    pytest.skip(TODO)


def test_evaluate_never_predicted_class_gets_zero_precision_without_error() -> None:
    pytest.skip(TODO)


def test_evaluate_does_not_fit_the_model() -> None:
    pytest.skip(TODO)


def test_compare_with_baseline_fits_baseline_on_train_only() -> None:
    pytest.skip(TODO)


def test_most_frequent_baseline_has_high_accuracy_and_low_macro_f1_on_imbalanced_data() -> None:
    """On the ~70/30 fixture the dummy accuracy is about 0.7 but macro F1 is far lower."""
    pytest.skip(TODO)


def test_compare_with_baseline_notes_explain_misleading_accuracy() -> None:
    pytest.skip(TODO)


def test_trained_model_beats_baseline_on_macro_f1_on_the_tiny_dataset() -> None:
    pytest.skip(TODO)


def test_format_comparison_table_has_the_documented_columns_and_one_row_per_model() -> None:
    """Header `model | accuracy | precision_negative | recall_negative | macro_f1`, rows for the
    tuned pipeline and the baseline, values equal to the EvaluationReport numbers."""
    pytest.skip(TODO)


def test_format_report_contains_every_label_and_the_confusion_matrix() -> None:
    pytest.skip(TODO)
