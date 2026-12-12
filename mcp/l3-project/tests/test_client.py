"""Test plan: your own client. Script the model like in tool-calling (autospecced
`AsyncAnthropic` with an `AsyncMock` `messages.create`); the MCP side is the in-memory server."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_to_anthropic_tools_maps_name_description_and_input_schema() -> None:
    pytest.skip(TODO)


def test_to_tool_result_marks_is_error() -> None:
    pytest.skip(TODO)


def test_run_conversation_executes_tool_calls_through_mcp() -> None:
    pytest.skip(TODO)


def test_run_conversation_feeds_tool_errors_back_to_the_model() -> None:
    pytest.skip(TODO)


def test_run_conversation_raises_after_max_turns() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_real_model_finds_a_customer_through_the_server() -> None:
    pytest.skip(TODO)
