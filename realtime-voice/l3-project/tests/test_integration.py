"""Deselected by default (`-m integration` / `-m live`)."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


@pytest.mark.integration
async def test_pg_booking_store_books_cancels_and_rejects_double_booking() -> None:
    """`PgBookingStore` against the Docker PostgreSQL: same behaviour as `FakeBookingStore`."""
    pytest.skip(TODO)


@pytest.mark.integration
def test_sip_or_twilio_call_reaches_same_agent_against_postgres() -> None:
    """Criterion 1: browser and phone share one `BookingAgent` over `PgBookingStore`."""
    pytest.skip(TODO)


@pytest.mark.live
async def test_anthropic_chat_model_streams_text_and_a_booking_tool_call() -> None:
    """`AnthropicChatModel` with a real key: a booking request yields text and a `ToolCall`."""
    pytest.skip(TODO)


@pytest.mark.live
async def test_scenarios_pass_with_synthesised_voice() -> None:
    """Criterion 4: synthesise each scenario's caller lines (`say` or a TTS API), run them through
    the configured real `SpeechToText` and the real chat model, then check the final bookings."""
    pytest.skip(TODO)
