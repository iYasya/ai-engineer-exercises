"""Test plan: the `VectorStore` contract on `InMemoryStore`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_replace_document_swaps_all_chunks_without_duplicates() -> None:
    pytest.skip(TODO)


def test_replace_document_twice_is_idempotent() -> None:
    pytest.skip(TODO)


def test_mark_failed_keeps_old_chunks_searchable() -> None:
    pytest.skip(TODO)


def test_delete_document_removes_all_its_chunks() -> None:
    pytest.skip(TODO)


def test_delete_unknown_document_is_a_noop() -> None:
    pytest.skip(TODO)


def test_search_returns_nearest_first_and_respects_k() -> None:
    pytest.skip(TODO)
