"""Test plan: ingestion, chunking, re-indexing (criteria 1 and 2)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_extract_markdown_keeps_heading_path_and_drops_front_matter() -> None:
    pytest.skip(TODO)


def test_extract_pdf_returns_one_section_per_page_with_page_number() -> None:
    """Build a tiny PDF in the test with pypdf."""
    pytest.skip(TODO)


def test_extract_pdf_rejects_unreadable_bytes() -> None:
    pytest.skip(TODO)


def test_chunks_respect_max_tokens_and_overlap_within_a_section() -> None:
    pytest.skip(TODO)


def test_chunks_never_cross_section_boundaries() -> None:
    pytest.skip(TODO)


def test_chunk_ids_are_deterministic_and_ord_is_contiguous() -> None:
    pytest.skip(TODO)


def test_chunk_carries_document_link_section_and_page_metadata() -> None:
    pytest.skip(TODO)


async def test_index_new_document_returns_added_and_stores_chunks() -> None:
    pytest.skip(TODO)


async def test_index_same_bytes_returns_unchanged_without_embedding_calls() -> None:
    """Assert `embedder.calls` did not grow."""
    pytest.skip(TODO)


async def test_index_changed_document_replaces_old_chunks_without_touching_others() -> None:
    pytest.skip(TODO)


async def test_removed_document_disappears_from_search_results() -> None:
    pytest.skip(TODO)


async def test_remove_unknown_document_returns_zero() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
async def test_corpus_has_at_least_1000_chunks_with_source_metadata() -> None:
    """Index the real corpus; mark `integration` if it needs pgvector."""
    pytest.skip(TODO)


@pytest.mark.integration
async def test_pgvector_store_upsert_replaces_chunks_atomically() -> None:
    """Against `docker compose up -d db` with `sql/schema.sql` applied."""
    pytest.skip(TODO)


@pytest.mark.integration
async def test_pgvector_search_applies_acl_filter_in_sql() -> None:
    pytest.skip(TODO)
