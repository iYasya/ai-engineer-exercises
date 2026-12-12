"""Test plan: streaming, states and Stop (project criterion 1)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


async def test_events_arrive_in_order_waiting_sources_streaming_deltas_done() -> None:
    """Use `build_service("Hello ", "Dana")` and collect the events."""
    pytest.skip(TODO)


async def test_waiting_state_is_emitted_before_any_provider_output() -> None:
    pytest.skip(TODO)


async def test_stop_closes_the_provider_stream() -> None:
    """Close the iterator after the first delta: `model.closed` must become 1."""
    pytest.skip(TODO)


async def test_cancelling_the_consumer_task_closes_the_provider_stream() -> None:
    """Run the stream in a task, cancel it during a `Pause`."""
    pytest.skip(TODO)


async def test_stopped_draft_keeps_partial_text_and_status_stopped() -> None:
    """The draft id comes from the first `StateEvent(WAITING)`."""
    pytest.skip(TODO)


async def test_stop_does_not_leave_a_running_provider_task() -> None:
    pytest.skip(TODO)


async def test_draft_is_stored_with_trace_id_and_source_ids() -> None:
    pytest.skip(TODO)


async def test_unknown_ticket_raises_key_error() -> None:
    pytest.skip(TODO)


def test_sse_frame_has_event_name_and_json_data() -> None:
    pytest.skip(TODO)


def test_sse_frame_survives_newlines_in_text() -> None:
    pytest.skip(TODO)
