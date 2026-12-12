"""Criteria 2 and 5: a run measures everything, separates infra errors, keeps traces."""

import pytest

from tests.conftest import TODO


def test_run_scores_every_case_and_aggregates_the_metrics() -> None:
    pytest.skip(TODO)


def test_run_reports_correct_refusal_rate() -> None:
    pytest.skip(TODO)


def test_run_reports_cost_per_query_and_latency_percentiles() -> None:
    pytest.skip(TODO)


def test_pipeline_exception_marks_error_not_failed() -> None:
    pytest.skip(TODO)


def test_error_cases_are_excluded_from_aggregates_and_counted_in_error_rate() -> None:
    pytest.skip(TODO)


def test_judge_exception_marks_error_and_run_continues() -> None:
    pytest.skip(TODO)


def test_run_stores_a_trace_per_case_with_its_id() -> None:
    pytest.skip(TODO)


def test_run_rejects_dataset_version_mismatch() -> None:
    pytest.skip(TODO)


def test_cli_smoke_subset_writes_a_run_with_all_versions_and_exit_code_0() -> None:
    """Use a factory that returns `ScriptedRag`; no network."""
    pytest.skip(TODO)


def test_cli_returns_2_for_an_invalid_dataset() -> None:
    pytest.skip(TODO)
