"""Test plan: eval set, metrics and the two tables (criteria 2 and 3)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_load_evalset_reads_labels_and_photos() -> None:
    pytest.skip(TODO)


def test_load_evalset_raises_for_missing_photo() -> None:
    pytest.skip(TODO)


def test_count_exact_match_counts_exact_matches_only() -> None:
    pytest.skip(TODO)


def test_mean_iou_over_matched_products_missed_product_scores_zero() -> None:
    pytest.skip(TODO)


def test_hallucinated_product_rate_counts_products_absent_from_truth() -> None:
    pytest.skip(TODO)


def test_invalid_reply_counts_as_all_wrong_and_does_not_abort_run() -> None:
    pytest.skip(TODO)


def test_aggregate_reports_cost_per_photo_and_p50_latency() -> None:
    pytest.skip(TODO)


def test_model_table_has_the_columns_of_the_project_text() -> None:
    """model | count exact match | mean box IoU | hallucinated-product rate | cost per photo |
    p50 latency."""
    pytest.skip(TODO)


def test_policy_table_has_one_row_per_policy() -> None:
    pytest.skip(TODO)


def test_policy_table_rejects_duplicate_policy_names() -> None:
    pytest.skip(TODO)


def test_aggregate_rejects_empty_input() -> None:
    pytest.skip(TODO)


def test_injection_photos_score_the_same_as_their_clean_versions() -> None:
    pytest.skip(TODO)
