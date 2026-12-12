"""Test plan: prompt caching, response cache and savings accounting."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_system_blocks_put_cache_control_on_the_static_instructions() -> None:
    pytest.skip(TODO)


def test_document_text_is_not_inside_the_cached_prefix() -> None:
    pytest.skip(TODO)


def test_empty_instructions_rejected() -> None:
    pytest.skip(TODO)


def test_response_key_ignores_user_but_changes_with_document_model_and_instructions() -> None:
    pytest.skip(TODO)


def test_response_cache_hit_makes_no_model_call() -> None:
    pytest.skip(TODO)


def test_response_cache_entry_expires_after_ttl() -> None:
    pytest.skip(TODO)


def test_failed_extraction_is_not_cached() -> None:
    pytest.skip(TODO)


def test_hit_is_recorded_as_zero_cost_from_cache() -> None:
    pytest.skip(TODO)


def test_savings_ledger_prompt_cache_read_saves_money() -> None:
    pytest.skip(TODO)


def test_savings_ledger_cache_write_shows_negative_saving_honestly() -> None:
    pytest.skip(TODO)


def test_savings_ledger_counts_original_cost_per_response_hit() -> None:
    pytest.skip(TODO)


def test_second_identical_request_costs_less_than_first_end_to_end() -> None:
    pytest.skip(TODO)


def test_format_savings_renders_a_row_per_mechanism_with_saving_percent() -> None:
    """`mechanism | requests | cost_without_cache | cost_with_cache | saving_%`."""
    pytest.skip(TODO)
