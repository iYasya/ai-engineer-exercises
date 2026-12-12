"""Tests never call the model or the network. `scripted_client(replies)` returns an autospecced
`AsyncAnthropic` whose `messages.create` returns the replies in order (build them with
`text_reply`) and whose `messages.parse` returns its own `parsed` replies in order (build them
with `draft_reply`, for the structured-output path `ModelDraft` recommends). `tables` is a
small in-memory schema and `embedder` a `KeywordEmbedder`.
Tests marked `integration` need the demo PostgreSQL database (`CHAT_SQL_DSN`), `live` tests
need `ANTHROPIC_API_KEY`; both are deselected by default."""

from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from unittest.mock import AsyncMock, MagicMock, create_autospec

import pytest
from anthropic import AsyncAnthropic
from anthropic.resources.messages import AsyncMessages
from anthropic.types import Message, ParsedMessage, ParsedTextBlock, TextBlock, Usage

from chat_sql.answer import ModelDraft
from chat_sql.guard import SqlGuard
from chat_sql.schema import ColumnInfo, KeywordEmbedder, TableInfo

ALLOWED = ["customer", "rental", "payment", "film"]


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


def draft_reply(draft: ModelDraft) -> ParsedMessage[ModelDraft]:
    """A `messages.parse` result whose `parsed_output` is `draft`."""
    return ParsedMessage[ModelDraft](
        id="msg_parsed",
        type="message",
        role="assistant",
        model="claude-opus-5-5",
        content=[
            ParsedTextBlock[ModelDraft](
                type="text", text=draft.model_dump_json(), parsed_output=draft
            )
        ],
        stop_reason="end_turn",
        usage=Usage(input_tokens=10, output_tokens=5),
    )


@pytest.fixture
def scripted_client() -> Callable[..., MagicMock]:
    def build(
        replies: Sequence[Message] = (),
        *,
        parsed: Sequence[ParsedMessage[ModelDraft]] = (),
    ) -> MagicMock:
        client: MagicMock = create_autospec(AsyncAnthropic, instance=True)
        client.messages = create_autospec(AsyncMessages, instance=True)
        client.messages.create = AsyncMock(side_effect=list(replies))
        client.messages.parse = AsyncMock(side_effect=list(parsed))
        return client

    return build


@pytest.fixture
def guard() -> SqlGuard:
    return SqlGuard(ALLOWED)


@pytest.fixture
def tables() -> list[TableInfo]:
    def t(name: str, comment: str, *cols: str, fks: tuple[str, ...] = ()) -> TableInfo:
        return TableInfo(name, comment, tuple(ColumnInfo(c, "text") for c in cols), fks)

    return [
        t("customer", "people who rent films", "customer_id", "first_name", "email"),
        t("rental", "film rentals", "rental_id", "customer_id", "rental_date", fks=("customer",)),
        t("payment", "payments for rentals", "payment_id", "rental_id", "amount", fks=("rental",)),
        t("film", "catalog of films", "film_id", "title", "rating"),
    ]


@pytest.fixture
def embedder() -> KeywordEmbedder:
    return KeywordEmbedder(["customer", "rental", "film", "payment", "rating", "people"])


@pytest.fixture
def dsn() -> str:
    value = os.environ.get("CHAT_SQL_DSN")
    if not value:
        pytest.skip("CHAT_SQL_DSN is not set")
    return value
