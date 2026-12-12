"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_same_agent_serves_webrtc_and_twilio_transports() -> None:
    """Criterion 1: run one scripted dialogue through `WebRtcTransport` (fake `RtcPeer`) and
    `TwilioTransport` (fake `TextSocket`), both with `FakeSpeechDetector`; final bookings are
    equal."""
    pytest.skip(TODO)


def test_agent_books_free_slot_and_writes_booking() -> None:
    pytest.skip(TODO)


def test_tool_errors_go_back_to_the_model_as_error_results() -> None:
    """Unknown tool, bad arguments and `SlotTakenError` become `ToolResult(is_error=True)`;
    check `ScriptedChatModel.tool_results_seen`."""
    pytest.skip(TODO)


def test_taken_slot_is_reported_without_creating_booking() -> None:
    pytest.skip(TODO)


def test_slow_slot_check_announces_it_is_checking() -> None:
    """Use FakeBookingStore(latency=2.5)."""
    pytest.skip(TODO)


def test_agent_stays_interruptible_during_slow_tool() -> None:
    pytest.skip(TODO)


def test_silent_gap_during_tool_is_measured() -> None:
    pytest.skip(TODO)
