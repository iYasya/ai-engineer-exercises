"""Data models shared by the stores, the context policy and the agent."""

from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from typing import Any

from pydantic import BaseModel, Field


class Role(StrEnum):
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"
    TOOL = "tool"


class Message(BaseModel):
    """One turn of a conversation. `content` is JSONB in PostgreSQL, so it may be a plain string
    or a structured payload (a tool call, a tool result)."""

    role: Role
    content: str | dict[str, Any] | list[Any]
    tokens: int = Field(default=0, ge=0, description="Token count stored with the row.")
    seq: int | None = Field(default=None, description="Position in the thread, set by the store.")
    tool_name: str | None = Field(default=None, description="Set for `Role.TOOL` messages.")


class MemoryKind(StrEnum):
    SEMANTIC = "semantic"  # stable facts and preferences ("prefers aisle seats")
    EPISODIC = "episodic"  # a specific past event ("trip to Lisbon, May 2025")
    PROCEDURAL = "procedural"  # how to behave ("always quote prices in EUR")


class Fact(BaseModel):
    """What the extractor returns, before it is stored."""

    key: str = Field(description="Normalised slot, e.g. `seat_preference`. Same key = same fact.")
    value: str
    kind: MemoryKind = MemoryKind.SEMANTIC
    importance: float = Field(default=0.5, ge=0.0, le=1.0)


class Memory(Fact):
    """A stored long-term record."""

    id: int
    user_id: str
    source_thread_id: str
    updated_at: datetime


class ScoredMemory(BaseModel):
    memory: Memory
    similarity: float
    recency: float
    importance: float
    score: float


class ContextBudget(BaseModel):
    """`max_tokens` is the hard limit for the whole context; `keep_last` is K verbatim turns."""

    max_tokens: int = Field(gt=0)
    keep_last: int = Field(ge=1)
