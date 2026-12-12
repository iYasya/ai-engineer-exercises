"""Test plan: context assembly and token budget."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_near_duplicate_chunks_are_dropped_keeping_the_best_scored() -> None:
    pytest.skip(TODO)


def test_context_never_exceeds_token_budget() -> None:
    pytest.skip(TODO)


def test_dropped_chunk_ids_are_reported_by_reason() -> None:
    pytest.skip(TODO)


def test_included_chunks_are_logged() -> None:
    """Use `caplog`."""
    pytest.skip(TODO)


def test_render_documents_wraps_each_chunk_in_document_tag_with_id() -> None:
    pytest.skip(TODO)


def test_render_documents_escapes_closing_tag_inside_chunk_text() -> None:
    pytest.skip(TODO)
