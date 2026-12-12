"""The seams of the project. Real implementations talk to Anthropic and PostgreSQL; tests use the
fakes from `travel_memory.fakes`."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

from travel_memory.models import Fact, Memory, Message, ScoredMemory


class ChatModel(Protocol):
    def complete(self, system: str, messages: Sequence[Message]) -> str:
        """Return the assistant's text for the given context."""
        ...


class Embedder(Protocol):
    dimensions: int

    def embed(self, texts: Sequence[str]) -> list[list[float]]:
        """One vector of length `dimensions` per text, in order."""
        ...


class TokenCounter(Protocol):
    def count(self, text: str) -> int: ...


class ThreadStore(Protocol):
    """Short-term memory: the full history of a thread, kept per `user_id` and `thread_id`."""

    def append(self, user_id: str, thread_id: str, messages: Sequence[Message]) -> None:
        """Add messages at the end; `seq` continues from the last stored one without gaps."""
        ...

    def load(self, user_id: str, thread_id: str) -> list[Message]:
        """All messages ordered by `seq`, with `seq`, `tokens` filled in. Unknown thread -> []."""
        ...


class MemoryStore(Protocol):
    """Long-term memory. Every method filters by `user_id`."""

    def upsert(self, user_id: str, thread_id: str, facts: Sequence[Fact]) -> list[Memory]:
        """Insert a fact, or update the existing record with the same `(user_id, key)`."""
        ...

    def search(self, user_id: str, query: str, limit: int = 5) -> list[ScoredMemory]:
        """Top `limit` memories by the combined relevance, recency and importance score."""
        ...

    def forget_user(self, user_id: str) -> int:
        """Delete every memory and thread of the user; return the number of rows removed."""
        ...
