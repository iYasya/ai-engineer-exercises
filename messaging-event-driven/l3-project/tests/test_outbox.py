"""Test plan: the API module and the relay, on FakeBroker and InMemoryRepository."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_upload_stores_document_and_outbox_row_together() -> None:
    pytest.skip(TODO)


def test_failed_save_leaves_neither_document_nor_outbox_row() -> None:
    pytest.skip(TODO)


def test_upload_does_not_touch_the_broker() -> None:
    pytest.skip(TODO)


def test_relay_publishes_unsent_rows_and_marks_them_sent() -> None:
    pytest.skip(TODO)


def test_broker_down_leaves_rows_unsent_and_next_run_publishes_them() -> None:
    pytest.skip(TODO)


def test_crash_between_publish_and_mark_sent_duplicates_but_never_loses() -> None:
    pytest.skip(TODO)


def test_relay_publishes_trace_id_and_event_type_as_attributes() -> None:
    pytest.skip(TODO)


def test_relay_uses_document_id_as_group_id() -> None:
    pytest.skip(TODO)
