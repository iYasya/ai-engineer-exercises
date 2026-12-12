"""Test plan: queue depth and message age at receive."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_depth_and_receive_age_are_reported_per_queue_and_dlq() -> None:
    """Age is `now - SentTimestamp` of a received message, filled in by the consumer."""
    pytest.skip(TODO)


def test_in_flight_messages_are_not_counted_as_visible() -> None:
    pytest.skip(TODO)


def test_prometheus_text_has_one_labeled_gauge_per_number() -> None:
    pytest.skip(TODO)
