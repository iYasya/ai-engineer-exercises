"""Test plan: Indexing and incremental updates. Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_index_populates_graph_and_vector_store() -> None:
    pytest.skip(TODO)


def test_reindexing_unchanged_document_makes_no_llm_call() -> None:
    pytest.skip(TODO)


def test_update_reextracts_only_changed_chunks() -> None:
    pytest.skip(TODO)


def test_update_drops_facts_only_the_old_version_asserted() -> None:
    pytest.skip(TODO)


def test_update_keeps_facts_asserted_by_other_documents() -> None:
    pytest.skip(TODO)


def test_update_of_unknown_document_behaves_like_index() -> None:
    pytest.skip(TODO)


def test_delete_removes_document_from_graph_and_vectors() -> None:
    pytest.skip(TODO)


def test_update_costs_less_than_full_rebuild() -> None:
    pytest.skip(TODO)
