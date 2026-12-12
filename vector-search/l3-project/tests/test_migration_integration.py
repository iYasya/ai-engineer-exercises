"""Alembic migration against a real PostgreSQL with pgvector (e.g. your own container)."""

from __future__ import annotations

import pytest

TODO = "not written yet"

pytestmark = pytest.mark.integration


def test_upgrade_creates_extension_table_and_hnsw_index(dsn: str) -> None:
    pytest.skip(TODO)


def test_index_uses_vector_cosine_ops_and_was_created_concurrently(dsn: str) -> None:
    """Hint: the migration file contains CONCURRENTLY inside an autocommit block."""
    pytest.skip(TODO)


def test_downgrade_removes_table_and_index(dsn: str) -> None:
    pytest.skip(TODO)


def test_explain_shows_index_scan_for_cosine_query_but_not_for_l2(dsn: str) -> None:
    pytest.skip(TODO)
