"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_llm_entry_priced_from_tokens_and_table() -> None:
    pytest.skip(TODO)


def test_cached_input_tokens_billed_at_cached_rate() -> None:
    pytest.skip(TODO)


def test_cache_write_tokens_billed_at_cache_write_rate() -> None:
    pytest.skip(TODO)


def test_non_llm_entry_uses_its_own_cost_usd() -> None:
    pytest.skip(TODO)


def test_unknown_model_raises_key_error() -> None:
    pytest.skip(TODO)


def test_cost_per_successful_task_includes_retries_and_failed_tasks() -> None:
    pytest.skip(TODO)


def test_cost_per_successful_task_exceeds_cost_per_call() -> None:
    pytest.skip(TODO)


def test_no_successful_tasks_raises_value_error() -> None:
    pytest.skip(TODO)


def test_entry_without_outcome_is_an_error() -> None:
    pytest.skip(TODO)


def test_breakdown_by_component_sums_to_total() -> None:
    pytest.skip(TODO)


def test_top_two_cost_drivers_are_ranked_with_shares() -> None:
    pytest.skip(TODO)


def test_explain_gap_cites_numbers_and_causes() -> None:
    pytest.skip(TODO)


def test_load_logs_reports_line_number_of_bad_line() -> None:
    pytest.skip(TODO)


def test_prices_scaled_by_factor_scale_total_cost() -> None:
    pytest.skip(TODO)


def test_cost_model_built_from_real_logs_in_data_dir() -> None:
    pytest.skip(TODO)
