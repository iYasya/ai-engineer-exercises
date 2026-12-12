"""PostgreSQL implementations of `DocumentRepository` and `ProcessedEvents` (psycopg 3).
Schema: `sql/schema.sql`."""

from __future__ import annotations

from collections.abc import Awaitable, Callable

from event_ingestion.events import DocumentEvent
from event_ingestion.models import Document, OutboxRow


class PostgresRepository:
    def __init__(self, dsn: str) -> None:
        self.dsn = dsn

    async def save_with_outbox(self, document: Document, event: DocumentEvent) -> None:
        raise NotImplementedError

    async def claim_unsent(self, limit: int) -> list[OutboxRow]:
        raise NotImplementedError

    async def mark_sent(self, row_ids: list[int]) -> None:
        raise NotImplementedError


class PostgresProcessedEvents:
    def __init__(self, dsn: str) -> None:
        self.dsn = dsn

    async def apply_once(
        self, consumer: str, event_id: str, effect: Callable[[], Awaitable[None]]
    ) -> bool:
        """INSERT into `processed_events` (unique violation -> already processed) and run the
        business effect in the same transaction. The effect must use that transaction too, so
        change this signature if your design needs a connection passed in."""
        raise NotImplementedError
