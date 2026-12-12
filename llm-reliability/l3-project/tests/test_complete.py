"""Test plan: non-streaming calls. Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_success_on_first_attempt_returns_response_and_one_trace() -> None:
    pytest.skip(TODO)


def test_429_is_retried_with_backoff() -> None:
    pytest.skip(TODO)


def test_retry_after_is_honoured_and_capped() -> None:
    pytest.skip(TODO)


def test_5xx_is_retried() -> None:
    pytest.skip(TODO)


def test_timeout_is_retried() -> None:
    pytest.skip(TODO)


def test_invalid_request_is_not_retried_nor_failed_over() -> None:
    pytest.skip(TODO)


def test_falls_back_after_retries_exhausted_and_flags_response() -> None:
    pytest.skip(TODO)


def test_all_routes_failing_raises_with_every_error() -> None:
    pytest.skip(TODO)


def test_backoff_grows_exponentially_with_jitter_and_cap() -> None:
    pytest.skip(TODO)


def test_trace_has_usage_latency_attempts_and_prompt_version() -> None:
    """One trace: provider, model, prompt version, token usage, latency, attempts, status and the
    provider's request id."""
    pytest.skip(TODO)
