"""Test plan: labelled set, report and CI gate (criteria 4 and 5)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_labelled_queries_file_has_at_least_100_unique_queries() -> None:
    pytest.skip(TODO)


def test_conversational_file_loads_15_cases_with_history_and_qrels() -> None:
    """`data/conversational.jsonl` loads through `load_labelled_queries`: 15 unique cases, each
    with a non-empty `history` and `relevant`."""
    pytest.skip(TODO)


def test_every_qrel_points_to_a_chunk_in_the_corpus() -> None:
    pytest.skip(TODO)


def test_load_rejects_duplicate_query_id_and_empty_relevant() -> None:
    pytest.skip(TODO)


def test_evaluate_reports_all_four_metrics_for_a_retriever() -> None:
    pytest.skip(TODO)


def test_evaluate_runs_each_query_under_its_own_tenant() -> None:
    pytest.skip(TODO)


def test_render_markdown_has_one_row_per_strategy() -> None:
    pytest.skip(TODO)


def test_regression_within_threshold_passes() -> None:
    pytest.skip(TODO)


def test_regression_exactly_at_threshold_passes() -> None:
    pytest.skip(TODO)


def test_regression_beyond_threshold_raises() -> None:
    pytest.skip(TODO)


def test_regression_default_threshold_is_0_02() -> None:
    pytest.skip(TODO)


def test_ci_gate_main_returns_1_on_regression() -> None:
    pytest.skip(TODO)
