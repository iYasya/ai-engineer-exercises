"""Part 1: event schema, emitter and trace join."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_shown_event_carries_trace_feature_and_versions() -> None:
    """All required fields are set from the emitter binding."""
    pytest.skip(TODO)


def test_empty_trace_id_is_rejected() -> None:
    """ValueError, nothing reaches the sink."""
    pytest.skip(TODO)


def test_decided_maps_to_accepted_edited_or_dismissed() -> None:
    """None / equal / different final text."""
    pytest.skip(TODO)


def test_task_completed_rejects_negative_duration() -> None:
    """"""
    pytest.skip(TODO)


def test_parse_event_rejects_unknown_name_and_extra_fields() -> None:
    """Frontend payloads are untrusted."""
    pytest.skip(TODO)


def test_parse_event_rejects_a_naive_timestamp() -> None:
    """`occurred_at` without a timezone is a ValidationError."""
    pytest.skip(TODO)


def test_emitted_events_land_in_product_events_and_join_traces() -> None:
    """`EventEmitter` -> `SqliteEventSink`; schema_check.sql finds no orphans for traced events,
    and a resent `event_id` stays one row."""
    pytest.skip(TODO)


def test_backend_and_frontend_payloads_parse_to_the_same_event() -> None:
    """Use a JSON sample posted by the frontend."""
    pytest.skip(TODO)


def test_every_demo_event_joins_a_trace() -> None:
    """Runs sql/schema_check.sql on the seeded data: 100% of events join a trace. Then insert one
    event with an unknown `trace_id` by hand: the check reports it as the only orphan."""
    pytest.skip(TODO)
