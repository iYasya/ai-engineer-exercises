"""Test plan: fan-out, filter policies and FIFO ordering, on FakeBroker."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_uploaded_event_reaches_only_the_parse_queue() -> None:
    pytest.skip(TODO)


def test_parsed_event_reaches_embed_and_summarize_queues() -> None:
    pytest.skip(TODO)


def test_third_queue_subscribes_without_changing_the_producer() -> None:
    pytest.skip(TODO)


def test_fifo_queue_delivers_one_document_in_order() -> None:
    pytest.skip(TODO)


def test_fifo_queue_processes_different_documents_in_parallel() -> None:
    pytest.skip(TODO)


def test_fifo_group_blocks_until_previous_message_is_deleted() -> None:
    pytest.skip(TODO)


def test_fifo_deduplicates_same_event_within_five_minutes() -> None:
    pytest.skip(TODO)
