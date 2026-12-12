"""Integration tests: need PostgreSQL with pgvector (`DOC_INGEST_DSN`). Deselected by default."""

from __future__ import annotations

import pytest

TODO = "not written yet"

pytestmark = pytest.mark.integration


def test_pgvector_store_satisfies_the_same_contract_as_in_memory() -> None:
    pytest.skip(TODO)


def test_replace_document_is_atomic_when_an_insert_fails() -> None:
    pytest.skip(TODO)


def test_delete_cascades_to_chunks() -> None:
    pytest.skip(TODO)


def test_full_sync_rerun_and_delete_against_postgres() -> None:
    pytest.skip(TODO)
