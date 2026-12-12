"""Test plan, criterion 2: state in PostgreSQL, resume after a restart."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_checkpoint_after_every_node() -> None:
    pytest.skip(TODO)


def test_state_round_trips_through_json() -> None:
    """AgentState -> JSON -> AgentState is equal."""
    pytest.skip(TODO)


def test_resume_continues_from_the_same_step() -> None:
    """Rebuild the agent on the same store; finished nodes must not run again."""
    pytest.skip(TODO)


def test_resume_of_a_finished_run_returns_it_unchanged() -> None:
    pytest.skip(TODO)


def test_resume_of_an_unknown_run_raises_key_error() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_postgres_save_and_load_round_trip() -> None:
    """integration"""
    pytest.skip(TODO)


@pytest.mark.integration
def test_postgres_resume_after_process_restart() -> None:
    """integration: a new connection and a new agent."""
    pytest.skip(TODO)


@pytest.mark.integration
def test_postgres_saving_the_same_step_twice_does_not_duplicate() -> None:
    """integration"""
    pytest.skip(TODO)
