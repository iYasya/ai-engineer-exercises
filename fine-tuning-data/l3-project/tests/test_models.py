"""Conversational schema and log conversion (project: dataset format)."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_valid_dialogue_passes() -> None:
    """System, user, assistant alternate and end with assistant."""
    pytest.skip(TODO)


def test_roles_must_alternate() -> None:
    """Two user messages in a row raise ValueError naming the index."""
    pytest.skip(TODO)


def test_last_message_must_be_assistant() -> None:
    """A dialogue ending with user is rejected."""
    pytest.skip(TODO)


def test_empty_or_whitespace_text_is_rejected() -> None:
    """Empty and whitespace-only contents raise."""
    pytest.skip(TODO)


def test_logs_map_speakers_and_merge_consecutive_turns() -> None:
    """customer->user, agent->assistant, merged."""
    pytest.skip(TODO)


def test_trailing_customer_turn_is_dropped() -> None:
    """No answer to learn from."""
    pytest.skip(TODO)


def test_unusable_logs_are_skipped_and_order_is_kept() -> None:
    """Invalid logs vanish; the order is stable."""
    pytest.skip(TODO)
