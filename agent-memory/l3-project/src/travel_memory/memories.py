"""Long-term memory in PostgreSQL with pgvector."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from datetime import UTC, datetime

import psycopg

from travel_memory.models import Fact, Memory, ScoredMemory
from travel_memory.protocols import Embedder


class PostgresMemoryStore:
    """`MemoryStore` over the `memories` table. The injected `clock` (returns an aware `now`)
    makes `updated_at` and recency testable."""

    def __init__(
        self,
        conn: psycopg.Connection[tuple[object, ...]],
        embedder: Embedder,
        clock: Callable[[], datetime] = lambda: datetime.now(UTC),
    ) -> None:
        self._conn = conn
        self._embedder = embedder
        self._clock = clock

    def upsert(self, user_id: str, thread_id: str, facts: Sequence[Fact]) -> list[Memory]:
        """`INSERT ... ON CONFLICT (user_id, key) DO UPDATE`: a changed value replaces the old one
        (new embedding, new `updated_at`, new `source_thread_id`), never a duplicate row."""
        raise NotImplementedError

    def search(self, user_id: str, query: str, limit: int = 5) -> list[ScoredMemory]:
        """Rank by pgvector similarity, recency and importance (see `scoring`). The SQL has
        `WHERE user_id = %s`: another tenant's rows can never appear."""
        raise NotImplementedError

    def forget_user(self, user_id: str) -> int:
        """Delete the user's memories and messages in one transaction; return the row count.
        Unknown user -> 0."""
        raise NotImplementedError
