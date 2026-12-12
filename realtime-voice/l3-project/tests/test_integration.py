"""Deselected by default (`-m integration` / `-m live`)."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


@pytest.mark.integration
def test_sip_or_twilio_call_reaches_same_agent_against_postgres() -> None:
    pytest.skip(TODO)


@pytest.mark.live
async def test_anthropic_chat_model_streams_text_and_a_booking_tool_call() -> None:
    """`AnthropicChatModel` with a real key: a booking request yields text and a `ToolCall`."""
    pytest.skip(TODO)
