"""Criterion 3: model response cache (a rerun makes no API calls)."""

import pytest

from tests.conftest import TODO


def test_key_changes_with_model_params_system_and_prompt() -> None:
    pytest.skip(TODO)


def test_key_is_stable_across_field_order() -> None:
    pytest.skip(TODO)


def test_second_identical_call_is_a_hit_without_inner_call() -> None:
    pytest.skip(TODO)


def test_rerun_of_a_whole_run_makes_zero_inner_calls() -> None:
    pytest.skip(TODO)


def test_changed_prompt_is_a_miss() -> None:
    pytest.skip(TODO)


def test_failed_inner_call_stores_nothing() -> None:
    pytest.skip(TODO)


def test_corrupt_cache_file_is_a_miss() -> None:
    pytest.skip(TODO)
