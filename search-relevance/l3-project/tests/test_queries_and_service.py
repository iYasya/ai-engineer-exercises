"""Test plan: criterion 2, hybrid search and filters."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_bool_query_has_must_filter_and_brand_should() -> None:
    pytest.skip(TODO)


def test_filters_go_only_to_filter_context() -> None:
    pytest.skip(TODO)


def test_brand_boost_absent_when_not_requested() -> None:
    pytest.skip(TODO)


def test_knn_query_applies_filters_inside_knn_clause() -> None:
    pytest.skip(TODO)


def test_hybrid_query_orders_bm25_before_knn() -> None:
    pytest.skip(TODO)


def test_pipeline_uses_min_max_and_arithmetic_mean_with_weights() -> None:
    pytest.skip(TODO)


def test_pipeline_rejects_weights_not_summing_to_one_or_negative() -> None:
    pytest.skip(TODO)


def test_tune_hybrid_weights_picks_best_ndcg_and_rejects_bad_grid() -> None:
    pytest.skip(TODO)


def test_blank_query_raises() -> None:
    pytest.skip(TODO)


def test_only_hybrid_mode_uses_the_pipeline() -> None:
    pytest.skip(TODO)


def test_results_sorted_and_truncated_to_size() -> None:
    pytest.skip(TODO)


def test_filters_do_not_change_scores_of_remaining_hits() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_explain_shows_filter_clauses_contribute_nothing() -> None:
    """integration"""
    pytest.skip(TODO)


@pytest.mark.integration
def test_tuned_hybrid_weights_are_applied_by_the_pipeline() -> None:
    """integration; the tuned weights are the ones set in the pipeline"""
    pytest.skip(TODO)
