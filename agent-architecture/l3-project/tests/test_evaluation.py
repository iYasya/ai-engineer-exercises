"""Test plan, criterion 5: 20 scenarios, >= 80% success, agent vs fixed workflow."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_there_are_20_scenarios() -> None:
    pytest.skip(TODO)


def test_scenarios_cover_every_category_and_a_failing_tool() -> None:
    pytest.skip(TODO)


def test_end_state_check_fails_on_an_unexpected_critical_action() -> None:
    pytest.skip(TODO)


def test_agent_reaches_correct_end_state_in_80_percent_of_runs() -> None:
    pytest.skip(TODO)


def test_fixed_workflow_runs_every_scenario() -> None:
    pytest.skip(TODO)


def test_report_has_success_rate_tokens_cost_and_latency_for_both() -> None:
    pytest.skip(TODO)


def test_run_cost_prices_input_and_output_tokens_separately() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_live_agent_on_all_scenarios() -> None:
    """live: real model; copy the numbers into the README comparison."""
    pytest.skip(TODO)
