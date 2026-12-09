"""Tests never call a real provider: `FakeProvider` returns scripted replies and records calls.
The store runs on SQLite in memory."""

from __future__ import annotations

from collections.abc import AsyncIterator, Sequence

import pytest
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.pool import StaticPool

from chat_service.models import ChatMessage, ProviderReply, TokenUsage
from chat_service.store import Base


class FakeProvider:
    name = "fake"

    def __init__(self, replies: Sequence[ProviderReply | Exception]) -> None:
        self.replies = list(replies)
        self.calls: list[tuple[str, list[ChatMessage], int]] = []

    async def complete(
        self, system: str, messages: Sequence[ChatMessage], *, max_tokens: int
    ) -> ProviderReply:
        self.calls.append((system, list(messages), max_tokens))
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return reply


def make_reply(text: str = "hi", *, truncated: bool = False) -> ProviderReply:
    return ProviderReply(
        text=text,
        usage=TokenUsage(input_tokens=10, output_tokens=5),
        provider="fake",
        model="fake-1",
        stop_reason="max_tokens" if truncated else "end_turn",
        truncated=truncated,
    )


@pytest.fixture
async def sessionmaker() -> AsyncIterator[async_sessionmaker[AsyncSession]]:
    engine = create_async_engine("sqlite+aiosqlite://", poolclass=StaticPool)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield async_sessionmaker(engine, expire_on_commit=False)
    await engine.dispose()
