"""Test plan: metrics and report on a labelled set (criterion 2)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_confusion_metrics_on_a_hand_computed_example() -> None:
    pytest.skip(TODO)


def test_metrics_are_none_when_a_denominator_is_zero() -> None:
    pytest.skip(TODO)


def test_confusion_metrics_rejects_mismatched_lengths() -> None:
    pytest.skip(TODO)


def test_load_examples_rejects_duplicate_id_and_rail_pairs() -> None:
    pytest.skip(TODO)


def test_labelled_set_has_200_plus_examples_with_all_three_kinds() -> None:
    """Checks `data/labelled.jsonl` once you have written it: Task 2's 100 responses, Task 6's 40
    requests and your own examples."""
    pytest.skip(TODO)


def test_evaluate_rail_only_scores_examples_labelled_for_that_rail() -> None:
    pytest.skip(TODO)


def test_report_has_a_row_per_rail_with_precision_recall_and_fpr() -> None:
    pytest.skip(TODO)


def test_report_renders_none_as_n_a() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_llm_classifier_rail_returns_a_score_in_range() -> None:
    pytest.skip(TODO)
