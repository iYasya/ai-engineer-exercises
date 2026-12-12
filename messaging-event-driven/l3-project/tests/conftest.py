"""Unit tests run on `FakeBroker` and the in-memory stores: no Docker, no network. Move time with
`broker.clock.advance(seconds)`. Tests marked `integration` need `docker compose up -d` and are
deselected by default (`uv run pytest -m integration` runs them)."""

from __future__ import annotations

import os
from datetime import UTC, datetime

import pytest

from event_ingestion.broker import DEFAULT_TOPOLOGY
from event_ingestion.events import DocumentEvent, EventType
from event_ingestion.fakes import FakeBroker, InMemoryProcessedEvents, InMemoryRepository


def make_event(
    event_id: str = "e1",
    document_id: str = "d1",
    event_type: EventType = "document.uploaded",
    trace_id: str = "t1",
) -> DocumentEvent:
    return DocumentEvent(
        event_id=event_id,
        event_type=event_type,
        document_id=document_id,
        trace_id=trace_id,
        occurred_at=datetime(2026, 1, 1, tzinfo=UTC),
    )


@pytest.fixture
async def broker() -> FakeBroker:
    fake = FakeBroker()
    await fake.create_topology(DEFAULT_TOPOLOGY)
    return fake


@pytest.fixture
def repo() -> InMemoryRepository:
    return InMemoryRepository()


@pytest.fixture
def processed() -> InMemoryProcessedEvents:
    return InMemoryProcessedEvents()


@pytest.fixture
def localstack_url() -> str:
    return os.environ.get("AWS_ENDPOINT_URL", "http://localhost:4566")


@pytest.fixture
def postgres_dsn() -> str:
    return os.environ.get(
        "DATABASE_URL", "postgresql://ingestion:ingestion@localhost:5432/ingestion"
    )
