"""PostgreSQL storage: conversations, messages, per-request usage. Implement the store."""

from __future__ import annotations

import uuid
from datetime import datetime

from sqlalchemy import ForeignKey, String, Text, func
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from chat_service.models import ChatMessage, ProviderReply


class Base(DeclarativeBase):
    pass


class ConversationRow(Base):
    __tablename__ = "conversations"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())


class MessageRow(Base):
    __tablename__ = "messages"

    id: Mapped[int] = mapped_column(primary_key=True)
    conversation_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("conversations.id"), index=True)
    role: Mapped[str] = mapped_column(String(16))
    content: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())


class UsageRow(Base):
    __tablename__ = "usage"

    id: Mapped[int] = mapped_column(primary_key=True)
    conversation_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("conversations.id"), index=True)
    provider: Mapped[str] = mapped_column(String(32))
    model: Mapped[str] = mapped_column(String(128))
    input_tokens: Mapped[int]
    output_tokens: Mapped[int]
    stop_reason: Mapped[str] = mapped_column(String(64))
    truncated: Mapped[bool]
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())


class ConversationNotFound(Exception):
    pass


class ConversationStore:
    def __init__(self, sessionmaker: async_sessionmaker[AsyncSession]) -> None:
        self.sessionmaker = sessionmaker

    async def create_conversation(self) -> uuid.UUID:
        raise NotImplementedError

    async def history(self, conversation_id: uuid.UUID) -> list[ChatMessage]:
        """Messages oldest first (order by `id`: rows saved in one transaction share
        `created_at`); `ConversationNotFound` for an unknown id."""
        raise NotImplementedError

    async def save_exchange(
        self, conversation_id: uuid.UUID, user_text: str, reply: ProviderReply
    ) -> None:
        """Store the user message, the assistant message and the usage row in one transaction."""
        raise NotImplementedError
