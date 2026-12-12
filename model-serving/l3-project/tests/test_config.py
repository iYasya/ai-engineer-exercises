"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_settings_from_env_reads_all_values() -> None:
    pytest.skip(TODO)


def test_settings_from_env_names_missing_variable() -> None:
    pytest.skip(TODO)


def test_settings_from_env_rejects_non_positive_timeout() -> None:
    pytest.skip(TODO)


def test_client_points_at_base_url_with_key() -> None:
    pytest.skip(TODO)


def test_task1_client_script_works_unchanged_after_switching_only_base_url_key_and_model() -> None:
    """Run the same app function against a hosted-style and a self-hosted settings pair."""
    pytest.skip(TODO)
