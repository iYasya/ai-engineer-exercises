"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_measure_request_records_ttft_and_total() -> None:
    """Use `streamer_factory` and `clock`."""
    pytest.skip(TODO)


def test_measure_request_stream_failure_becomes_error_sample() -> None:
    pytest.skip(TODO)


def test_measure_request_timeout_becomes_error_sample() -> None:
    pytest.skip(TODO)


def test_run_step_respects_concurrency_limit() -> None:
    pytest.skip(TODO)


def test_run_step_sends_requested_number_of_requests() -> None:
    pytest.skip(TODO)


def test_run_step_rejects_invalid_arguments() -> None:
    pytest.skip(TODO)


def test_percentile_interpolates_linearly() -> None:
    pytest.skip(TODO)


def test_percentile_rejects_empty_and_out_of_range() -> None:
    pytest.skip(TODO)


def test_summarize_ignores_failed_samples_for_p95_but_counts_them_in_error_rate() -> None:
    pytest.skip(TODO)


def test_summarize_step_without_successes_never_meets_slo() -> None:
    pytest.skip(TODO)


def test_find_max_concurrency_returns_largest_passing_candidate() -> None:
    pytest.skip(TODO)


def test_find_max_concurrency_stops_at_first_failure() -> None:
    pytest.skip(TODO)


def test_find_max_concurrency_returns_none_when_first_candidate_fails() -> None:
    pytest.skip(TODO)


def test_find_max_concurrency_rejects_empty_or_unsorted_candidates() -> None:
    pytest.skip(TODO)


def test_render_report_lists_every_step_and_the_max_concurrency() -> None:
    """Check the columns `concurrency, requests, p50 TTFT, p95 TTFT, error rate`, one row per step
    and the closing maximum-concurrency line."""
    pytest.skip(TODO)


def test_main_exit_code_2_when_environment_is_missing() -> None:
    pytest.skip(TODO)
