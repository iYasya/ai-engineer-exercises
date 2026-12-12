"""Test plan: retrieval and the permission filter (criterion 4)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


async def test_retrieve_returns_most_relevant_chunk_first() -> None:
    pytest.skip(TODO)


async def test_retrieve_drops_chunks_below_threshold_and_may_return_empty() -> None:
    pytest.skip(TODO)


async def test_retrieve_blank_question_raises_value_error() -> None:
    pytest.skip(TODO)


async def test_forbidden_document_chunks_never_reach_the_context() -> None:
    """End to end through `RagService`: inspect `ScriptedGenerator.contexts` and the citations."""
    pytest.skip(TODO)


async def test_permission_filter_is_passed_to_the_store_not_applied_after_top_k() -> None:
    """Use `store.searches`; a forbidden doc must not eat top-k slots."""
    pytest.skip(TODO)


async def test_public_document_without_acl_is_readable_by_everyone() -> None:
    pytest.skip(TODO)
