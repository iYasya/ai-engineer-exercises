"""Test plan: retry and degradation instead of a failed run (criterion 4)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_transient_error_is_retried_with_exponential_backoff() -> None:
    """Read the delays from `RecordingSleep`."""
    pytest.skip(TODO)


def test_timeout_counts_as_a_failed_attempt() -> None:
    """Use a runner that awaits forever and a tiny `timeout_s`."""
    pytest.skip(TODO)


def test_researcher_failure_degrades_and_run_continues() -> None:
    pytest.skip(TODO)


def test_analyst_failure_degrades_and_writer_notes_the_gap() -> None:
    pytest.skip(TODO)


def test_writer_failure_after_retries_fails_the_run_without_sending() -> None:
    pytest.skip(TODO)


def test_success_after_retry_is_recorded_with_attempt_count() -> None:
    pytest.skip(TODO)


def test_cancellation_is_not_swallowed() -> None:
    pytest.skip(TODO)
