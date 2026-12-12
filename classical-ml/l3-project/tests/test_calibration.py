"""Test plan: criterion 4a, calibrated probabilities (Brier score, calibration plot)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_calibrate_requires_calibration_rows_outside_training() -> None:
    pytest.skip(TODO)


def test_calibrate_rejects_unknown_method() -> None:
    pytest.skip(TODO)


def test_calibrated_model_predicts_proba_on_raw_rows_and_is_savable() -> None:
    pytest.skip(TODO)


def test_temporal_calibration_split_puts_calibration_periods_last() -> None:
    pytest.skip(TODO)


def test_temporal_calibration_split_rejects_empty_sides() -> None:
    pytest.skip(TODO)


def test_brier_score_improves_or_is_reported_when_it_does_not() -> None:
    """Brier score before and after, both on the later period the model was not trained on."""
    pytest.skip(TODO)


def test_calibration_report_curves_have_matching_lengths() -> None:
    pytest.skip(TODO)


def test_calibration_is_evaluated_on_rows_not_used_by_the_calibrator() -> None:
    pytest.skip(TODO)


def test_plot_calibration_writes_an_image_file_without_a_display() -> None:
    pytest.skip(TODO)
