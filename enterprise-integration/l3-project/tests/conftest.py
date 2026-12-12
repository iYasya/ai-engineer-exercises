"""Fixtures. Nothing here touches the network or a real LLM. `scripted_client` returns an
autospecced `AsyncAnthropic` whose `messages.create` returns the given replies in order."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from datetime import UTC, datetime
from unittest.mock import AsyncMock, MagicMock, create_autospec

import pytest
from anthropic import AsyncAnthropic
from anthropic.resources.messages import AsyncMessages
from anthropic.types import Message, TextBlock, Usage

from enterprise_assistant.models import Document
from enterprise_assistant.oidc import FakeIdp, TokenValidator
from enterprise_assistant.source import FakeSource

AUDIENCE = "api://assistant"


def make_doc(doc_id: str, principals: set[str], text: str = "quarterly budget notes") -> Document:
    return Document(doc_id, f"Title {doc_id}", text, frozenset(principals), datetime.now(UTC))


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


@pytest.fixture
def scripted_client() -> Callable[[Sequence[Message]], MagicMock]:
    def build(replies: Sequence[Message]) -> MagicMock:
        client: MagicMock = create_autospec(AsyncAnthropic, instance=True)
        client.messages = create_autospec(AsyncMessages, instance=True)
        client.messages.create = AsyncMock(side_effect=list(replies))
        return client

    return build


@pytest.fixture
def idp() -> FakeIdp:
    return FakeIdp()


@pytest.fixture
def validator(idp: FakeIdp) -> TokenValidator:
    return TokenValidator(idp.issuer, AUDIENCE, idp)


@pytest.fixture
def source() -> FakeSource:
    """Groups: `eng` contains `alice` and the nested group `eng-leads` (contains `bob`).
    Documents: `d-eng` readable by `eng`, `d-private` readable only by `carol`."""
    src = FakeSource()
    src.set_group("eng", {"alice"}, {"eng-leads"})
    src.set_group("eng-leads", {"bob"}, set())
    src.put(make_doc("d-eng", {"eng"}))
    src.put(make_doc("d-private", {"carol"}, "salary review"))
    return src
