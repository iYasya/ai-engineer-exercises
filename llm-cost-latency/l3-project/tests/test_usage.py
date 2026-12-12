"""Test plan: usage recorder, cost and the p50/p95 report."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_cost_counts_input_and_output_at_separate_prices() -> None:
    pytest.skip(TODO)


def test_cost_prices_cache_write_and_read_at_their_own_rates() -> None:
    pytest.skip(TODO)


def test_unknown_model_raises_instead_of_costing_zero() -> None:
    pytest.skip(TODO)


def test_recorder_stores_every_call_with_feature_user_model_and_cost() -> None:
    pytest.skip(TODO)


def test_percentile_interpolates_and_rejects_empty_input() -> None:
    pytest.skip(TODO)


def test_report_groups_by_feature_with_cost_p50_p95() -> None:
    pytest.skip(TODO)


def test_report_latency_ignores_cache_hits_but_cost_includes_them() -> None:
    pytest.skip(TODO)


def test_report_cached_token_share() -> None:
    pytest.skip(TODO)


def test_cost_by_user_sums_per_user() -> None:
    pytest.skip(TODO)


def test_format_report_renders_a_table() -> None:
    """Columns `feature | calls | cost_usd | p50_ms | p95_ms | cached_share`."""
    pytest.skip(TODO)
