"""Fixtures: a fixed clock, a seeded set of documents with known defects, in-memory quarantine
and lineage. Nothing here touches the network or Marquez."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta

import pytest

from kb_quality.lineage import InMemoryLineage
from kb_quality.models import Row
from kb_quality.quarantine import InMemoryQuarantine

NOW = datetime(2026, 1, 15, 12, 0, tzinfo=UTC)


@pytest.fixture
def now() -> datetime:
    return NOW


@pytest.fixture
def quarantine() -> InMemoryQuarantine:
    return InMemoryQuarantine()


@pytest.fixture
def lineage() -> InMemoryLineage:
    return InMemoryLineage()


@pytest.fixture
def good_rows() -> list[Row]:
    """Ten valid parsed documents, all updated within the last 24 hours."""
    text = "Reset your password from the account settings page and confirm by email. " * 3
    return [
        {
            "document_id": f"doc-{i}",
            "language": "en",
            "text": text,
            "updated_at": NOW - timedelta(hours=i),
        }
        for i in range(10)
    ]


@pytest.fixture
def dirty_rows(good_rows: list[Row]) -> list[Row]:
    """`good_rows` plus one record per defect: null id (index 10), duplicate id (11, collides
    with doc-0), unknown language (12), too short (13), junk characters (14), future
    `updated_at` (15)."""
    base = good_rows[0]
    return [
        *good_rows,
        {**base, "document_id": None},
        {**base, "document_id": "doc-0"},
        {**base, "document_id": "doc-x1", "language": "xx"},
        {**base, "document_id": "doc-x2", "text": "too short"},
        # junk split into "words", so it trips only the non-alpha filter, not `min_words`
        {**base, "document_id": "doc-x3", "text": "#$%^ &*() _+=< >{}[ ]|~ " * 20},
        {**base, "document_id": "doc-x4", "updated_at": NOW + timedelta(days=2)},
    ]
