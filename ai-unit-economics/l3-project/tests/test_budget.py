"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

from pathlib import Path

import pytest

TODO = "not written yet"


def test_below_warn_threshold_allows_default_model() -> None:
    pytest.skip(TODO)


def test_warn_threshold_below_degrade_threshold_warns_on_default_model() -> None:
    pytest.skip(TODO)


def test_at_eighty_percent_degrades_to_smaller_model_with_warning() -> None:
    pytest.skip(TODO)


def test_boundary_exactly_eighty_percent() -> None:
    pytest.skip(TODO)


def test_estimate_pushing_over_limit_blocks_with_upgrade_offer() -> None:
    pytest.skip(TODO)


def test_blocked_decision_has_no_model() -> None:
    pytest.skip(TODO)


def test_record_accumulates_spend_per_user() -> None:
    pytest.skip(TODO)


def test_budgets_are_independent_per_user_and_plan() -> None:
    pytest.skip(TODO)


def test_plan_wide_budget_blocks_every_user_of_the_plan_when_exhausted() -> None:
    pytest.skip(TODO)


def test_plan_wide_soft_limit_degrades_before_users_hit_their_own() -> None:
    pytest.skip(TODO)


def test_new_month_starts_from_zero() -> None:
    pytest.skip(TODO)


def test_unknown_plan_raises_key_error() -> None:
    pytest.skip(TODO)


def test_concurrent_requests_do_not_lose_spend() -> None:
    pytest.skip(TODO)


def test_sqlite_store_keeps_spend_across_connections(tmp_path: Path) -> None:
    pytest.skip(TODO)


def test_sqlite_store_add_is_atomic_under_threads(tmp_path: Path) -> None:
    pytest.skip(TODO)
