"""Test plan: hard token budgets per request and per user."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_request_over_input_limit_is_refused_before_any_model_call() -> None:
    pytest.skip(TODO)


def test_request_over_output_limit_is_refused() -> None:
    pytest.skip(TODO)


def test_user_over_daily_limit_is_refused() -> None:
    pytest.skip(TODO)


def test_budget_is_per_user() -> None:
    pytest.skip(TODO)


def test_daily_window_resets_with_the_clock() -> None:
    pytest.skip(TODO)


def test_charge_adds_real_tokens_including_cache_tokens() -> None:
    pytest.skip(TODO)


def test_refused_request_charges_nothing_and_records_no_spend() -> None:
    pytest.skip(TODO)


def test_cache_hit_is_not_charged_to_user_budget() -> None:
    pytest.skip(TODO)


def test_count_input_tokens_uses_count_tokens_endpoint() -> None:
    pytest.skip(TODO)


def test_budget_exceeded_carries_scope_limit_and_needed() -> None:
    pytest.skip(TODO)
