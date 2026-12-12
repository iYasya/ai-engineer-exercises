"""Domain objects and the persistence port of the API module."""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import Protocol

from event_ingestion.events import DocumentEvent


@dataclass(frozen=True)
class Document:
    id: str
    filename: str
    content: bytes


@dataclass
class OutboxRow:
    id: int
    event: DocumentEvent
    sent: bool = False


class DocumentRepository(Protocol):
    async def save_with_outbox(self, document: Document, event: DocumentEvent) -> None:
        """Insert the document and its outbox row in ONE transaction: both or neither."""
        ...

    async def claim_unsent(self, limit: int) -> list[OutboxRow]:
        """Oldest unsent rows first. With several relays use `FOR UPDATE SKIP LOCKED` or accept
        duplicates (consumers are idempotent)."""
        ...

    async def mark_sent(self, row_ids: list[int]) -> None: ...


class ProcessedEvents(Protocol):
    async def apply_once(
        self, consumer: str, event_id: str, effect: Callable[[], Awaitable[None]]
    ) -> bool:
        """Run `effect` and record `(consumer, event_id)` in ONE transaction. Returns False and
        does not run `effect` if the pair is already recorded (the unique constraint decides, so
        two concurrent deliveries cannot both win). If `effect` raises, nothing is recorded."""
        ...
