"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_settings_read_from_environment_variables() -> None:
    pytest.skip(TODO)


def test_missing_required_variable_fails_at_startup_naming_the_field() -> None:
    pytest.skip(TODO)


def test_api_key_never_appears_in_repr_or_logs() -> None:
    pytest.skip(TODO)


def test_env_example_lists_every_required_setting() -> None:
    """Parse `.env.example` and compare with the required fields of `Settings`."""
    pytest.skip(TODO)


def test_no_secret_values_committed_in_repo_or_dockerfile() -> None:
    """`.env.example` has an empty API key; `.env` is in `.gitignore` and `.dockerignore`."""
    pytest.skip(TODO)
