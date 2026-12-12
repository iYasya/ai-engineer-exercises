"""Fixtures: an in-memory warehouse and a recording sink. No network."""

from __future__ import annotations

import sqlite3
from collections.abc import Iterator
from datetime import UTC, datetime
from itertools import count

import pytest

from ai_metrics.events import EventEmitter, InMemorySink
from ai_metrics.warehouse import connect


@pytest.fixture
def conn() -> Iterator[sqlite3.Connection]:
    connection = connect()
    yield connection
    connection.close()


@pytest.fixture
def sink() -> InMemorySink:
    return InMemorySink()


@pytest.fixture
def emitter(sink: InMemorySink) -> EventEmitter:
    ids = count(1)
    return EventEmitter(
        sink,
        feature="reply-assist",
        prompt_version="p3",
        model_version="m1",
        clock=lambda: datetime(2026, 1, 5, 12, 0, tzinfo=UTC),
        id_factory=lambda: f"evt-{next(ids)}",
    )
