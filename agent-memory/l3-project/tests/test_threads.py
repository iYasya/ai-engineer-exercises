"""Criterion 1: the conversation survives a service restart."""

import pytest

pytestmark = pytest.mark.integration

TODO = "write this test"


def test_history_round_trips_with_seq_role_content_and_tokens() -> None:
    """Messages come back ordered with seq starting at 0 and JSONB content intact."""
    pytest.skip(TODO)


def test_new_store_on_a_new_connection_returns_the_same_history() -> None:
    """Simulates a restart: close the connection, open another, build a fresh store and agent."""
    pytest.skip(TODO)


def test_agent_continues_the_same_thread_after_restart_without_losses() -> None:
    """Criterion 1 end to end: the answer after restart depends on a fact from before it."""
    pytest.skip(TODO)


def test_append_continues_seq_without_gaps_across_calls() -> None:
    """Several append calls to one thread."""
    pytest.skip(TODO)


def test_concurrent_appends_to_one_thread_keep_seq_unique() -> None:
    """Two connections append at once; no duplicate or skipped seq."""
    pytest.skip(TODO)


def test_same_thread_id_for_two_users_does_not_mix() -> None:
    """The thread id is only unique per user."""
    pytest.skip(TODO)
