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


def test_classify_mutation_returns_label_for_a_document() -> None:
    """The GraphQL side of the style comparison; an unknown id is a GraphQL error."""
    pytest.skip(TODO)


def test_subscription_streams_tokens_in_order() -> None:
    pytest.skip(TODO)
