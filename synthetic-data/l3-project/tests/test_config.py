"""Test plan for the versioned config (criterion 1)."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_config_hash_is_stable_for_equal_configs() -> None:
    pytest.skip(TODO)


def test_config_hash_changes_when_any_field_changes() -> None:
    pytest.skip(TODO)


def test_config_hash_changes_when_a_prompt_version_changes() -> None:
    pytest.skip(TODO)


def test_default_models_are_the_cheap_bulk_model() -> None:
    """`generator_model` and `judge_model` default to `BULK_MODEL`, and the id is not hard-coded
    anywhere outside `config.py`."""
    pytest.skip(TODO)


def test_load_config_round_trips_and_names_the_file_on_error() -> None:
    pytest.skip(TODO)
