"""Short-term memory in PostgreSQL."""

from __future__ import annotations

from collections.abc import Sequence

import psycopg

from travel_memory.models import Message
from travel_memory.protocols import TokenCounter


class PostgresThreadStore:
    """`ThreadStore` over the `messages` table. Survives a process restart: a new instance on the
    same database returns the same history."""

    def __init__(self, conn: psycopg.Connection[tuple[object, ...]], counter: TokenCounter) -> None:
        self._conn = conn
        self._counter = counter

    def append(self, user_id: str, thread_id: str, messages: Sequence[Message]) -> None:
        """Store `messages` after the last `seq`, computing `tokens` when it is 0. Two concurrent
        appends to one thread must not produce duplicate or skipped `seq` values."""
        raise NotImplementedError

    def load(self, user_id: str, thread_id: str) -> list[Message]:
        """Ordered by `seq`. A thread of another user with the same id is never returned."""
        raise NotImplementedError
