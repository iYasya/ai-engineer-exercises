"""Test plan: background ingestion. Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_chunk_ids_are_deterministic() -> None:
    pytest.skip(TODO)


def test_worker_indexes_document_and_marks_job_done() -> None:
    pytest.skip(TODO)


def test_empty_queue_returns_false() -> None:
    pytest.skip(TODO)


def test_failed_job_is_requeued_with_incremented_attempts() -> None:
    pytest.skip(TODO)


def test_job_goes_to_dead_letter_after_max_attempts() -> None:
    pytest.skip(TODO)


def test_crash_mid_document_then_retry_leaves_no_duplicate_chunks() -> None:
    pytest.skip(TODO)


def test_reingesting_updated_document_replaces_old_chunks() -> None:
    pytest.skip(TODO)


def test_worker_spans_join_the_trace_of_the_enqueuing_request() -> None:
    pytest.skip(TODO)
