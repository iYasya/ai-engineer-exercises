"""Criterion 3: ten cross-session scenarios, plus the agent's wiring."""

import pytest

pytestmark = pytest.mark.integration

TODO = "write this test"


def test_reply_puts_top_5_memories_into_the_system_prompt() -> None:
    """Use ScriptedChatModel(echo_context=True) and inspect calls."""
    pytest.skip(TODO)


def test_reply_persists_user_and_assistant_messages() -> None:
    """Both are in the thread store afterwards."""
    pytest.skip(TODO)


def test_end_session_stores_extracted_facts_with_source_thread() -> None:
    """Scripted extractor reply."""
    pytest.skip(TODO)


def test_ten_cross_session_scenarios_use_stored_preferences() -> None:
    """Table of (session 1 facts, session 2 question, expected preference in context)."""
    pytest.skip(TODO)


def test_updated_preference_replaces_the_old_one_across_sessions() -> None:
    """Session 1 says window, session 2 says aisle; session 3 sees only aisle."""
    pytest.skip(TODO)


def test_forget_me_removes_everything_and_next_session_starts_empty() -> None:
    """End to end through the agent."""
    pytest.skip(TODO)


def test_other_users_preferences_never_reach_the_prompt() -> None:
    """End to end isolation."""
    pytest.skip(TODO)
