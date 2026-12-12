"""Test plan: `schema.execute` with a `Context(store, llm)`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_nested_documents_chunks_query_returns_data() -> None:
    pytest.skip(TODO)


def test_nested_query_without_dataloader_shows_n_plus_one() -> None:
    """Compare `store.query_count` for 30 documents before and after the DataLoader."""
    pytest.skip(TODO)


def test_dataloader_batches_chunks_into_one_call() -> None:
    pytest.skip(TODO)


def test_too_deep_query_is_rejected() -> None:
    pytest.skip(TODO)


def test_too_complex_query_is_rejected() -> None:
    pytest.skip(TODO)


def test_introspection_is_off_in_production() -> None:
    pytest.skip(TODO)


def test_persisted_query_id_is_accepted_and_unknown_id_rejected() -> None:
    pytest.skip(TODO)


def test_classify_mutation_returns_union_members_for_success_and_errors() -> None:
    pytest.skip(TODO)


def test_subscription_streams_tokens_in_order() -> None:
    pytest.skip(TODO)
