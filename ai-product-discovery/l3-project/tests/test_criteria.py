"""Test plan: success and kill criteria, go/no-go, interaction pattern."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_criteria_are_frozen_and_reject_a_non_date_fixed_on() -> None:
    pytest.skip(TODO)


def test_go_when_all_success_criteria_met() -> None:
    pytest.skip(TODO)


def test_stop_when_pass_rate_below_kill_threshold() -> None:
    pytest.skip(TODO)


def test_stop_when_cost_above_kill_ceiling() -> None:
    pytest.skip(TODO)


def test_reshape_when_p95_latency_above_kill_threshold() -> None:
    pytest.skip(TODO)


def test_reshape_when_a_success_criterion_is_missed_but_no_kill() -> None:
    pytest.skip(TODO)


def test_evaluate_criteria_rejects_missing_cost() -> None:
    pytest.skip(TODO)


def test_choose_pattern_picks_augmentation_when_errors_are_expensive() -> None:
    pytest.skip(TODO)


def test_choose_pattern_picks_automation_only_when_strictly_cheaper() -> None:
    pytest.skip(TODO)


def test_choose_pattern_rejects_rates_outside_0_1() -> None:
    pytest.skip(TODO)


def test_choose_pattern_uses_the_fp_fn_rates_measured_on_the_labelled_set() -> None:
    """Feed the rates from `compute_metrics` into `choose_pattern`; the decision matches the
    hand-built FP/FN error-cost table."""
    pytest.skip(TODO)
