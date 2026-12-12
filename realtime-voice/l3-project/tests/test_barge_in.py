"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_truncate_keeps_only_played_part_of_reply() -> None:
    """Criterion 3."""
    pytest.skip(TODO)


def test_truncate_zero_ms_leaves_empty_text() -> None:
    pytest.skip(TODO)


def test_truncate_beyond_total_leaves_text_unchanged() -> None:
    pytest.skip(TODO)


def test_truncate_unknown_or_user_item_raises() -> None:
    pytest.skip(TODO)


def test_speech_started_clears_transport_and_stops_generation() -> None:
    pytest.skip(TODO)


def test_history_after_interruption_has_no_unheard_text() -> None:
    """Assert on `heard_text()` and the next model input."""
    pytest.skip(TODO)


def test_closing_call_mid_reply_leaves_no_pending_tasks() -> None:
    pytest.skip(TODO)
