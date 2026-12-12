"""The outbox relay: a process separate from the API that publishes committed events."""

from __future__ import annotations

import asyncio

from event_ingestion.broker import Broker
from event_ingestion.models import DocumentRepository


class OutboxRelay:
    def __init__(
        self, repo: DocumentRepository, broker: Broker, topic: str, *, batch_size: int = 50
    ) -> None:
        self.repo = repo
        self.broker = broker
        self.topic = topic
        self.batch_size = batch_size

    async def run_once(self) -> int:
        """Publish up to `batch_size` unsent rows (oldest first, `message_attributes` with the
        row's trace id, `group_id` = document id, `dedup_id` = event id) and mark each sent only
        after its publish succeeded. A publish failure stops the batch, leaves that row unsent
        and does not raise: the next run retries it. Returns the number published. A crash
        between publish and `mark_sent` means a duplicate, never a loss (at-least-once)."""
        raise NotImplementedError

    async def run_forever(self, stop: asyncio.Event, *, interval: float = 1.0) -> None:
        """Loop `run_once`, sleeping `interval` when idle, until `stop` is set."""
        raise NotImplementedError
