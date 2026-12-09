"""Test plan: replace each `pytest.skip` with a real test. Add your own on top (≥ 15 in total)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_returns_a_result_per_url_in_input_order() -> None:
    pytest.skip(TODO)


def test_empty_url_list_returns_empty_result() -> None:
    pytest.skip(TODO)


def test_requests_run_concurrently() -> None:
    pytest.skip(TODO)


def test_never_more_than_max_concurrency_in_flight() -> None:
    pytest.skip(TODO)


def test_timeout_is_applied_per_attempt() -> None:
    pytest.skip(TODO)


def test_retries_on_timeout_then_succeeds() -> None:
    pytest.skip(TODO)


def test_retries_on_5xx() -> None:
    pytest.skip(TODO)


def test_does_not_retry_on_4xx() -> None:
    pytest.skip(TODO)


def test_gives_up_after_max_retries() -> None:
    pytest.skip(TODO)


def test_backoff_grows_exponentially_and_is_capped() -> None:
    pytest.skip(TODO)


def test_one_failing_url_does_not_fail_the_batch() -> None:
    pytest.skip(TODO)


def test_transport_error_becomes_a_failed_result() -> None:
    pytest.skip(TODO)


def test_closes_its_own_client_but_not_a_passed_one() -> None:
    pytest.skip(TODO)


def test_summarize_counts_success_failure_and_retries() -> None:
    pytest.skip(TODO)


def test_summarize_percentiles() -> None:
    pytest.skip(TODO)


def test_summarize_empty_results() -> None:
    pytest.skip(TODO)
