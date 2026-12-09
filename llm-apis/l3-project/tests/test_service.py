"""Test plan: `ChatService` with `FakeProvider` and the SQLite store. Replace each `pytest.skip`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_new_conversation_gets_an_id_and_stores_both_messages() -> None:
    pytest.skip(TODO)


def test_history_is_restored_and_sent_oldest_first() -> None:
    pytest.skip(TODO)


def test_usage_row_written_per_request() -> None:
    pytest.skip(TODO)


def test_truncated_reply_is_flagged_and_stored() -> None:
    pytest.skip(TODO)


def test_unknown_conversation_id_raises() -> None:
    pytest.skip(TODO)


def test_provider_error_saves_nothing() -> None:
    pytest.skip(TODO)


def test_switching_provider_needs_no_code_change() -> None:
    pytest.skip(TODO)
