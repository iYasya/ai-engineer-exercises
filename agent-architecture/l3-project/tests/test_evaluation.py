"""Test plan, criterion 5: 20 scenarios x 3 runs, >= 80% success, agent vs Task 1 fixed workflow."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_there_are_20_scenarios() -> None:
    pytest.skip(TODO)


def test_scenarios_cover_every_category_and_a_failing_tool() -> None:
    pytest.skip(TODO)


def test_end_state_check_fails_on_an_unexpected_critical_action() -> None:
    pytest.skip(TODO)


def test_success_rate_is_successes_over_runs_with_a_scripted_runner() -> None:
    """Pure aggregation: a scripted `Runner` that succeeds in a known share of runs; `evaluate`
    with `repeats=3` reports runs == 3 x scenarios and the exact success rate. No model, no 80%."""
    pytest.skip(TODO)


def test_threshold_check_passes_at_80_percent_and_fails_below() -> None:
    """Pure, through `meets_threshold`: 48 of 60 runs passes, 47 of 60 does not."""
    pytest.skip(TODO)


def test_latency_percentile_p50_and_p95() -> None:
    pytest.skip(TODO)


def test_fixed_workflow_runs_every_scenario() -> None:
    pytest.skip(TODO)


def test_comparison_table_has_success_rate_cost_p50_and_p95_for_both() -> None:
    pytest.skip(TODO)


def test_run_cost_prices_input_and_output_tokens_separately() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_live_agent_reaches_correct_end_state_in_80_percent_of_runs() -> None:
    """live: real model, `evaluate(..., repeats=3)` on the 20 scenarios, assert success rate >= 0.8;
    copy the numbers into the README comparison."""
    pytest.skip(TODO)


@pytest.mark.live
def test_live_fixed_workflow_on_all_scenarios() -> None:
    """live: same scenarios and repeats for the Task 1 fixed workflow, for the README table."""
    pytest.skip(TODO)
