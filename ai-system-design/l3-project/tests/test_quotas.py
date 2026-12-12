"""Test plan: per-tenant quotas. Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_request_over_rpm_limit_raises_quota_exceeded_with_retry_after() -> None:
    pytest.skip(TODO)


def test_tokens_over_tpm_limit_raises_quota_exceeded() -> None:
    pytest.skip(TODO)


def test_daily_budget_is_enforced_across_minute_windows() -> None:
    pytest.skip(TODO)


def test_rejected_request_leaves_no_tokens_counted() -> None:
    pytest.skip(TODO)


def test_settle_refunds_difference_between_estimate_and_actual() -> None:
    pytest.skip(TODO)


def test_failed_call_settled_with_zero_costs_nothing() -> None:
    pytest.skip(TODO)


def test_window_resets_after_clock_advances() -> None:
    pytest.skip(TODO)


def test_noisy_tenant_at_its_limit_does_not_affect_another_tenant() -> None:
    pytest.skip(TODO)
