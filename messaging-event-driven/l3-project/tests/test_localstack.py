"""Integration plan: needs LocalStack and PostgreSQL (`docker compose up -d`).

Use the `localstack_url` and `postgres_dsn` fixtures."""

from __future__ import annotations

import pytest

TODO = "not written yet"

pytestmark = pytest.mark.integration


def test_topology_creates_queues_dlqs_subscriptions_and_is_idempotent() -> None:
    pytest.skip(TODO)


def test_filter_policy_routes_events_by_type() -> None:
    pytest.skip(TODO)


def test_end_to_end_upload_to_all_consumers_with_one_trace_id() -> None:
    pytest.skip(TODO)


def test_duplicate_delivery_applies_effect_once_in_postgres() -> None:
    pytest.skip(TODO)


def test_consumer_killed_mid_processing_message_returns_after_visibility_timeout() -> None:
    pytest.skip(TODO)


def test_slow_handler_without_heartbeat_produces_a_duplicate() -> None:
    pytest.skip(TODO)


def test_slow_handler_with_heartbeat_produces_none() -> None:
    pytest.skip(TODO)


def test_poison_message_reaches_dlq_after_three_attempts() -> None:
    pytest.skip(TODO)


def test_start_message_move_task_returns_dead_letters_to_the_queue() -> None:
    pytest.skip(TODO)


def test_crash_after_commit_before_publish_does_not_lose_the_event() -> None:
    pytest.skip(TODO)


def test_fifo_order_per_document_and_content_based_dedup() -> None:
    pytest.skip(TODO)


def test_queue_metrics_reflect_backlog_and_receive_age() -> None:
    """Depth from `GetQueueAttributes`; age from the `SentTimestamp` of received messages."""
    pytest.skip(TODO)


def test_received_message_carries_the_sent_timestamp_system_attribute() -> None:
    pytest.skip(TODO)
