"""Stores behind protocols, with in-memory fakes. The fakes stand in for PostgreSQL, pgvector,
a Redis-like cache and provider-side storage; they are test infrastructure and already work."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Protocol

import anthropic
import psycopg


@dataclass(slots=True)
class ConversationRow:
    conversation_id: str
    user_id: str
    created_at: datetime
    content: str | None  # None once retention removed it
    tokens: int
    cost: float
    prompt_version: str


class ConversationStore(Protocol):
    async def add(self, row: ConversationRow) -> None: ...
    async def rows_for_user(self, user_id: str) -> list[ConversationRow]: ...
    async def delete_user(self, user_id: str) -> int:
        """Delete all rows of the user (content and metadata); return the count."""
        ...

    async def clear_content_before(self, cutoff: datetime) -> int:
        """Set `content = None` on rows with `created_at < cutoff` that still have content; keep
        every metadata column. Return how many rows were cleared (0 on a repeated call)."""
        ...


class ContentPartitions(Protocol):
    """Monthly partitions of the content table (`conversation_contents_YYYY_MM`)."""

    async def list_partitions(self) -> list[str]: ...
    async def drop_partition(self, name: str) -> None:
        """Run `retention.drop_partition_sql(name)`: a `DROP TABLE`, never a `DELETE`."""
        ...


class VectorIndex(Protocol):
    async def delete_user(self, user_id: str) -> int: ...
    async def count_for_user(self, user_id: str) -> int: ...


class ResponseCache(Protocol):
    async def delete_user(self, user_id: str) -> int: ...
    async def keys_for_user(self, user_id: str) -> list[str]: ...


class ProviderStorage(Protocol):
    """Objects kept by the provider (files, stored responses) that the API can delete."""

    async def delete_user_objects(self, user_id: str) -> int: ...
    async def object_ids_for_user(self, user_id: str) -> list[str]: ...


class AuditLog(Protocol):
    async def append(self, event: str, user_ref: str, details: dict[str, int]) -> None:
        """Record an event. `user_ref` is an opaque reference (e.g. a hash), never raw user data."""
        ...


class InMemoryConversations:
    def __init__(self) -> None:
        self.rows: list[ConversationRow] = []

    async def add(self, row: ConversationRow) -> None:
        self.rows.append(row)

    async def rows_for_user(self, user_id: str) -> list[ConversationRow]:
        return [r for r in self.rows if r.user_id == user_id]

    async def delete_user(self, user_id: str) -> int:
        before = len(self.rows)
        self.rows = [r for r in self.rows if r.user_id != user_id]
        return before - len(self.rows)

    async def clear_content_before(self, cutoff: datetime) -> int:
        cleared = 0
        for row in self.rows:
            if row.created_at < cutoff and row.content is not None:
                row.content = None
                cleared += 1
        return cleared


class PostgresStore:
    """`ConversationStore` and `ContentPartitions` over the schema in `db/schema.sql`: metadata in
    `conversation_metadata`, content in the monthly-partitioned `conversation_contents`.
    Used only by `integration` tests and in production; the default run never connects."""

    def __init__(self, conn: psycopg.AsyncConnection[tuple[object, ...]]) -> None:
        self._conn = conn

    async def add(self, row: ConversationRow) -> None:
        raise NotImplementedError

    async def rows_for_user(self, user_id: str) -> list[ConversationRow]:
        raise NotImplementedError

    async def delete_user(self, user_id: str) -> int:
        """Delete from both tables in one transaction; return the number of conversations."""
        raise NotImplementedError

    async def clear_content_before(self, cutoff: datetime) -> int:
        """Delete content rows older than `cutoff` that are not in a partition dropped whole."""
        raise NotImplementedError

    async def list_partitions(self) -> list[str]:
        """Child tables of `conversation_contents` (from `pg_inherits`)."""
        raise NotImplementedError

    async def drop_partition(self, name: str) -> None:
        raise NotImplementedError


class PgVectorIndex:
    """`VectorIndex` over the `ticket_embeddings` table (pgvector, see `db/schema.sql`): the
    vector, its chunk and the `user_id` sit in one row, so erasure deletes all three. Used only by
    `integration` tests and in production; the default run never connects."""

    def __init__(self, conn: psycopg.AsyncConnection[tuple[object, ...]]) -> None:
        self._conn = conn

    async def delete_user(self, user_id: str) -> int:
        """Delete every embedding row of the user; return the count (0 on a repeated call)."""
        raise NotImplementedError

    async def count_for_user(self, user_id: str) -> int:
        raise NotImplementedError


class AnthropicFileStorage:
    """`ProviderStorage` over the Anthropic Files API (`client.files.delete(file_id)`).

    The Files API has no per-user query, so ownership comes from the `provider_files` table
    (`file_id`, `user_id`), written whenever a file is uploaded for a user. `delete_user_objects`
    deletes each file at the provider, then its ownership row; a file already gone at the provider
    (404, `anthropic.NotFoundError`) counts as deleted so a retry is safe. Other API errors
    propagate. Never called in the default test run."""

    def __init__(
        self,
        client: anthropic.AsyncAnthropic,
        conn: psycopg.AsyncConnection[tuple[object, ...]],
    ) -> None:
        self._client = client
        self._conn = conn

    async def delete_user_objects(self, user_id: str) -> int:
        raise NotImplementedError

    async def object_ids_for_user(self, user_id: str) -> list[str]:
        raise NotImplementedError


@dataclass(slots=True)
class InMemoryUserStore:
    """One fake for the vector index, cache and provider storage: `items[user_id] -> ids`."""

    items: dict[str, list[str]] = field(default_factory=dict)
    fail_delete: bool = False  # simulate a store outage during erasure

    def put(self, user_id: str, item_id: str) -> None:
        self.items.setdefault(user_id, []).append(item_id)

    async def _delete(self, user_id: str) -> int:
        if self.fail_delete:
            raise ConnectionError("store unavailable")
        return len(self.items.pop(user_id, []))

    async def _ids(self, user_id: str) -> list[str]:
        return list(self.items.get(user_id, []))

    # VectorIndex
    async def delete_user(self, user_id: str) -> int:
        return await self._delete(user_id)

    async def count_for_user(self, user_id: str) -> int:
        return len(await self._ids(user_id))

    # ResponseCache
    async def keys_for_user(self, user_id: str) -> list[str]:
        return await self._ids(user_id)

    # ProviderStorage
    async def delete_user_objects(self, user_id: str) -> int:
        return await self._delete(user_id)

    async def object_ids_for_user(self, user_id: str) -> list[str]:
        return await self._ids(user_id)


@dataclass(slots=True)
class InMemoryAuditLog:
    entries: list[tuple[str, str, dict[str, int]]] = field(default_factory=list)

    async def append(self, event: str, user_ref: str, details: dict[str, int]) -> None:
        self.entries.append((event, user_ref, dict(details)))
