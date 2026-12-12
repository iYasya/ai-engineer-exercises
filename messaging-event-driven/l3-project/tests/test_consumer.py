"""Test plan: the consumer on FakeBroker: idempotency, heartbeats, backoff, concurrency."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_handled_message_is_deleted_only_after_success() -> None:
    pytest.skip(TODO)


def test_failing_handler_leaves_message_for_redelivery() -> None:
    pytest.skip(TODO)


def test_same_event_delivered_twice_applies_effect_once() -> None:
    pytest.skip(TODO)


def test_effect_error_records_nothing_so_retry_runs_it_again() -> None:
    pytest.skip(TODO)


def test_without_heartbeat_slow_handler_gets_a_duplicate_in_another_consumer() -> None:
    pytest.skip(TODO)


def test_heartbeat_keeps_slow_message_invisible() -> None:
    pytest.skip(TODO)


def test_heartbeat_stops_on_stale_receipt() -> None:
    pytest.skip(TODO)


def test_rate_limited_message_is_delayed_with_growing_backoff_not_failed() -> None:
    pytest.skip(TODO)


def test_retry_after_overrides_backoff() -> None:
    pytest.skip(TODO)


def test_concurrency_never_exceeds_the_cap() -> None:
    pytest.skip(TODO)


def test_trace_id_from_attributes_reaches_the_handler() -> None:
    pytest.skip(TODO)


def test_missing_trace_id_does_not_fail_the_message() -> None:
    pytest.skip(TODO)
