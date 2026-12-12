"""Test plan: the three handlers with a dict-backed `ProcessingStore` fake you write and a
scripted `AsyncAnthropic` (no network)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_parse_stores_text_and_records_parsed_event_through_the_outbox() -> None:
    """Same document id and trace id, a new event id; nothing is published directly."""
    pytest.skip(TODO)


def test_embed_replaces_embeddings_so_a_second_run_does_not_duplicate() -> None:
    pytest.skip(TODO)


def test_summarize_rate_limit_error_becomes_rate_limited_with_retry_after() -> None:
    pytest.skip(TODO)


def test_summarize_stores_the_summary() -> None:
    pytest.skip(TODO)
