"""Criteria 2 and 4: cat/dog detector metrics and error analysis."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_evaluate_detector_perfect_predictions_give_map_one() -> None:
    """Mark `heavy` (torchmetrics)."""
    pytest.skip(TODO)


def test_evaluate_detector_reports_per_class_ap_for_cat_and_dog() -> None:
    """Mark `heavy`."""
    pytest.skip(TODO)


def test_evaluate_detector_rejects_length_mismatch() -> None:
    pytest.skip(TODO)


def test_photo_without_cat_or_dog_is_rejected() -> None:
    """`PhotoChecker(FakeClassifier(), FakeDetector([]))` raises `NoAnimalError`; a detection
    below `animal_threshold` counts as none."""
    pytest.skip(TODO)


def test_iou_known_values_identical_disjoint_and_half_overlap() -> None:
    pytest.skip(TODO)


def test_iou_zero_for_degenerate_boxes() -> None:
    pytest.skip(TODO)


def test_map_50_95_and_per_class_ap_are_recorded_for_coco_val2017_cat_dog_images() -> None:
    """Manual check: the numbers are in the README."""
    pytest.skip(TODO)


def test_classify_error_detects_missed_and_extra_animal() -> None:
    pytest.skip(TODO)


def test_classify_error_flags_loose_box_between_thresholds() -> None:
    pytest.skip(TODO)


def test_classify_error_returns_none_for_clean_image() -> None:
    pytest.skip(TODO)


def test_collect_errors_reports_wrong_breed_and_detector_cause() -> None:
    pytest.skip(TODO)


def test_collect_errors_returns_empty_for_clean_photo() -> None:
    pytest.skip(TODO)


def test_worst_examples_returns_twenty_sorted_worst_first_with_stable_ties() -> None:
    pytest.skip(TODO)


def test_render_report_groups_by_cause_largest_group_first() -> None:
    pytest.skip(TODO)


def test_render_report_handles_empty_input() -> None:
    pytest.skip(TODO)
