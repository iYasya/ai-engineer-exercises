"""Test plan: the worker (criteria 2 and 3), with `HashEmbedder` and `InMemoryStore`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_first_run_indexes_every_document() -> None:
    pytest.skip(TODO)


def test_rerun_on_unchanged_documents_makes_no_embedding_call() -> None:
    """Check embedder.calls and report.skipped_unchanged."""
    pytest.skip(TODO)


def test_changed_document_is_reindexed_and_old_chunks_replaced() -> None:
    pytest.skip(TODO)


def test_deleted_document_disappears_with_all_its_chunks() -> None:
    pytest.skip(TODO)


def test_transient_embedding_error_is_retried_with_backoff() -> None:
    pytest.skip(TODO)


def test_document_failing_all_attempts_is_marked_failed_and_run_continues() -> None:
    pytest.skip(TODO)


def test_loader_error_fails_immediately_without_retries() -> None:
    pytest.skip(TODO)


def test_failed_document_keeps_previous_chunks_searchable() -> None:
    pytest.skip(TODO)


def test_failed_document_is_retried_on_next_run() -> None:
    pytest.skip(TODO)


def test_reindex_all_after_embedding_model_change() -> None:
    pytest.skip(TODO)
