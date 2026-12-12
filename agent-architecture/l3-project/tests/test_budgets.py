"""Test plan, criterion 3: budgets, loop control, stop reasons, tool failures."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_step_limit_stops_the_run_with_step_limit() -> None:
    pytest.skip(TODO)


def test_token_limit_stops_the_run_with_token_limit() -> None:
    pytest.skip(TODO)


def test_same_call_three_times_is_stuck() -> None:
    """Script the model so a node repeats with identical args."""
    pytest.skip(TODO)


def test_canonical_call_ignores_key_order() -> None:
    pytest.skip(TODO)


def test_every_finished_run_has_a_stop_reason() -> None:
    pytest.skip(TODO)


def test_orders_api_failure_is_recorded_and_the_run_continues() -> None:
    pytest.skip(TODO)


def test_failing_tool_does_not_lose_checkpointed_progress() -> None:
    pytest.skip(TODO)
