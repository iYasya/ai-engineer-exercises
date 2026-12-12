"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_baseline_matches_plan_margin() -> None:
    pytest.skip(TODO)


def test_price_plus_fifty_percent_lowers_margin() -> None:
    pytest.skip(TODO)


def test_price_minus_fifty_percent_raises_margin() -> None:
    pytest.skip(TODO)


def test_top_decile_triple_usage_scales_only_top_users() -> None:
    pytest.skip(TODO)


def test_combined_scenario_is_worst_case() -> None:
    pytest.skip(TODO)


def test_inputs_are_not_mutated() -> None:
    pytest.skip(TODO)


def test_default_scenarios_cover_all_required_cases() -> None:
    pytest.skip(TODO)


def test_margin_table_per_plan_covers_every_default_scenario() -> None:
    pytest.skip(TODO)
