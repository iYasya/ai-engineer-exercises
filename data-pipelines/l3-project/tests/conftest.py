"""Fixtures. `FakeSource` (in `sources.py`) is working test infrastructure; the in-memory warehouse
and watermark store are yours to implement, so tests using them fail until you do."""

from __future__ import annotations

from collections.abc import Callable
from datetime import UTC, date, datetime

import pytest

from kb_pipeline.sources import FakeSource
from kb_pipeline.warehouse import InMemoryWarehouse, InMemoryWatermarks


@pytest.fixture
def at() -> Callable[[date, int], datetime]:
    """`at(date(2026, 3, 1), 9)` -> 2026-03-01 09:00 UTC."""

    def build(day: date, hour: int = 0) -> datetime:
        return datetime(day.year, day.month, day.day, hour, tzinfo=UTC)

    return build


@pytest.fixture
def articles() -> FakeSource:
    return FakeSource("articles")


@pytest.fixture
def tickets() -> FakeSource:
    return FakeSource("tickets")


@pytest.fixture
def files() -> FakeSource:
    return FakeSource("files")


@pytest.fixture
def warehouse() -> InMemoryWarehouse:
    return InMemoryWarehouse()


@pytest.fixture
def watermarks() -> InMemoryWatermarks:
    return InMemoryWatermarks()
