"""Test plan: limits enforced in code (criterion 3)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_cost_usd_uses_pricing_per_million_tokens() -> None:
    pytest.skip(TODO)


def test_step_limit_stops_the_run_with_partial_report() -> None:
    pytest.skip(TODO)


def test_token_limit_stops_the_run_with_partial_report() -> None:
    pytest.skip(TODO)


def test_cost_limit_stops_the_run_with_partial_report() -> None:
    pytest.skip(TODO)


def test_retried_and_degraded_attempts_count_toward_budget() -> None:
    """Script `AgentError("...", usage)` outcomes; their usage lands in `StepRecord.usage`."""
    pytest.skip(TODO)


def test_endless_delegation_is_cut_by_depth_limit() -> None:
    """A scripted agent that always delegates again must terminate."""
    pytest.skip(TODO)


def test_partial_report_is_flagged_with_the_stop_reason() -> None:
    pytest.skip(TODO)


def test_budget_check_order_is_deterministic_when_two_limits_hit_together() -> None:
    pytest.skip(TODO)


def test_partial_result_still_needs_human_approval_before_sending() -> None:
    pytest.skip(TODO)
