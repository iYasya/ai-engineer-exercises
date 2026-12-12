"""Fixtures over the fakes in `tests/fakes.py`, plus a scripted `AsyncAnthropic` for the
generator adapters. Tests never call a model or a database unless marked `integration`/`live`."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from unittest.mock import AsyncMock, MagicMock, create_autospec

import pytest
from anthropic import AsyncAnthropic
from anthropic.resources.messages import AsyncMessages
from anthropic.types import Message, TextBlock, Usage

from rag_service.models import Principal, SourceDocument
from tests.fakes import HashEmbedder, InMemoryVectorStore, KeywordReranker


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
def embedder() -> HashEmbedder:
    return HashEmbedder()


@pytest.fixture
def store() -> InMemoryVectorStore:
    return InMemoryVectorStore()


@pytest.fixture
def reranker() -> KeywordReranker:
    return KeywordReranker()


@pytest.fixture
def employee() -> Principal:
    return Principal(user_id="u1", groups=frozenset({"staff"}))


@pytest.fixture
def outsider() -> Principal:
    return Principal(user_id="u2", groups=frozenset())


def make_document(
    doc_id: str, *, acl: frozenset[str] = frozenset(), digest: str = "h1"
) -> SourceDocument:
    return SourceDocument(
        doc_id=doc_id,
        title=doc_id,
        link=f"https://wiki.example/{doc_id}",
        content_hash=digest,
        acl_groups=acl,
    )
