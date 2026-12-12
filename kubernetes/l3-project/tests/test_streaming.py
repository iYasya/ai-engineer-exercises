"""Test plan: SSE stream, in-flight accounting, graceful shutdown (criteria 2 and 3).

Drive the app with `httpx2.AsyncClient(transport=httpx2.ASGITransport(app=app),
base_url="http://test")` in async tests (`asyncio_mode = "auto"`). Starlette's `TestClient` needs
the `httpx` package, which is not installed here."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_stream_emits_token_events_then_done() -> None:
    pytest.skip(TODO)


def test_provider_outage_becomes_error_event_not_dropped_connection() -> None:
    pytest.skip(TODO)


def test_stream_longer_than_max_stream_seconds_ends_with_error_event() -> None:
    pytest.skip(TODO)


def test_tracker_counts_inflight_and_decrements_on_exception() -> None:
    pytest.skip(TODO)


def test_metrics_expose_inflight_requests_gauge() -> None:
    pytest.skip(TODO)


def test_drain_rejects_new_streams_with_503_and_retry_after() -> None:
    pytest.skip(TODO)


def test_wait_drained_returns_true_when_active_streams_finish() -> None:
    pytest.skip(TODO)


def test_wait_drained_returns_false_on_timeout() -> None:
    pytest.skip(TODO)


def test_shutdown_sequence_lets_active_stream_finish_after_sigterm() -> None:
    """Hint: start a slow FakeStreamer stream, call shutdown_sequence, assert it got `done`."""
    pytest.skip(TODO)


def test_summarize_counts_broken_and_refused_streams() -> None:
    pytest.skip(TODO)


def test_summarize_empty_results_is_all_zero() -> None:
    pytest.skip(TODO)
