"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_gross_margin_is_revenue_minus_variable_cost() -> None:
    pytest.skip(TODO)


def test_margin_pct_negative_when_cost_exceeds_revenue() -> None:
    pytest.skip(TODO)


def test_revenue_scales_with_seats() -> None:
    pytest.skip(TODO)


def test_zero_revenue_raises_value_error() -> None:
    pytest.skip(TODO)


def test_breakeven_tasks_where_cost_equals_seat_price() -> None:
    pytest.skip(TODO)


def test_breakeven_rejects_non_positive_task_cost() -> None:
    pytest.skip(TODO)


def test_users_above_breakeven_sorted_by_cost() -> None:
    pytest.skip(TODO)


def test_margin_table_for_the_20_and_50_dollar_plans_on_1000_synthetic_users() -> None:
    pytest.skip(TODO)


def test_unprofitable_task_count_is_the_breakeven_of_the_measured_task_cost() -> None:
    pytest.skip(TODO)
