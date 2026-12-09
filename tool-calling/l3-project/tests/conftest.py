"""Tests never call the model. `scripted_client(replies)` returns an autospecced
`AsyncAnthropic` whose `messages.create` is an `AsyncMock` returning the replies in order;
build them with `text_reply` and `tool_reply`. It is typed as `MagicMock` so
`client.messages.create.call_args_list` type-checks; `cast` it to pass into `Assistant`."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import Any
from unittest.mock import AsyncMock, MagicMock, create_autospec

import pytest
from anthropic import AsyncAnthropic
from anthropic.resources.messages import AsyncMessages
from anthropic.types import Message, TextBlock, ToolUseBlock, Usage

from crm_assistant.auth import UserContext
from crm_assistant.crm import FakeCrm


def text_reply(text: str) -> Message:
    return Message(
        id="msg_text",
        type="message",
        role="assistant",
        model="claude-opus-5-5",
        content=[TextBlock(type="text", text=text)],
        stop_reason="end_turn",
        usage=Usage(input_tokens=10, output_tokens=5),
    )


def tool_reply(*calls: tuple[str, str, dict[str, Any]]) -> Message:
    """`tool_reply(("toolu_1", "find_customer", {"query": "acme"}), ...)`."""
    return Message(
        id="msg_tools",
        type="message",
        role="assistant",
        model="claude-opus-5-5",
        content=[ToolUseBlock(type="tool_use", id=i, name=n, input=a) for i, n, a in calls],
        stop_reason="tool_use",
        usage=Usage(input_tokens=10, output_tokens=5),
    )


@pytest.fixture
def scripted_client() -> Callable[[Sequence[Message]], MagicMock]:
    def build(replies: Sequence[Message]) -> MagicMock:
        client: MagicMock = create_autospec(AsyncAnthropic, instance=True)
        client.messages = create_autospec(AsyncMessages, instance=True)
        client.messages.create = AsyncMock(side_effect=list(replies))
        return client

    return build


@pytest.fixture
def crm() -> FakeCrm:
    return FakeCrm.seeded()


@pytest.fixture
def agent() -> UserContext:
    return UserContext(user_id="u1", role="agent", customer_ids=frozenset({"c1"}))
