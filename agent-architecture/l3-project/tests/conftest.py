"""Tests never call the model. `scripted_client(replies)` returns an autospecced `AsyncAnthropic`
whose `messages.create` is an `AsyncMock` returning the replies in order; build them with
`text_reply`. It is typed as `MagicMock` so `call_args_list` type-checks; `cast` it to pass it
into `Deps`. Running out of replies raises `StopAsyncIteration`, which a test should treat as
"the agent called the model more often than scripted"."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from unittest.mock import AsyncMock, MagicMock, create_autospec

import pytest
from anthropic import AsyncAnthropic
from anthropic.resources.messages import AsyncMessages
from anthropic.types import Message, TextBlock, Usage

from support_agent.backends import FakeHelpdesk, FakeOrdersApi, KnowledgeBase
from support_agent.checkpoint import InMemoryCheckpointer


def text_reply(text: str, *, tokens: int = 15) -> Message:
    """A model reply; `tokens` is the total of input and output tokens in `usage`."""
    return Message(
        id="msg_text",
        type="message",
        role="assistant",
        model="claude-opus-5-5",
        content=[TextBlock(type="text", text=text)],
        stop_reason="end_turn",
        usage=Usage(input_tokens=tokens - 5, output_tokens=5),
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
def kb() -> KnowledgeBase:
    return KnowledgeBase.seeded()


@pytest.fixture
def orders() -> FakeOrdersApi:
    return FakeOrdersApi.seeded()


@pytest.fixture
def helpdesk() -> FakeHelpdesk:
    return FakeHelpdesk()


@pytest.fixture
def checkpointer() -> InMemoryCheckpointer:
    return InMemoryCheckpointer()
