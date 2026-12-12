"""Test plan: state saved after every step; resume without repeating steps (criterion 2)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_state_is_saved_after_every_step() -> None:
    """Count saves or inspect the store between steps."""
    pytest.skip(TODO)


def test_resume_skips_completed_steps() -> None:
    """After a crash, only the unfinished agent is invoked again."""
    pytest.skip(TODO)


def test_resume_after_crash_before_save_reruns_only_that_step() -> None:
    """Use `store.fail_next_save`."""
    pytest.skip(TODO)


def test_resume_restores_usage_and_cost_totals() -> None:
    pytest.skip(TODO)


def test_resume_of_awaiting_approval_run_asks_gate_again_without_rerunning_agents() -> None:
    pytest.skip(TODO)


def test_resume_of_sent_or_rejected_run_does_nothing() -> None:
    pytest.skip(TODO)


def test_resume_unknown_run_raises_key_error() -> None:
    pytest.skip(TODO)


def test_sqlite_store_survives_a_new_instance() -> None:
    """Open the same `tmp_path` file with a second `SqliteRunStore`."""
    pytest.skip(TODO)


def test_unfinished_lists_running_and_awaiting_runs() -> None:
    pytest.skip(TODO)
