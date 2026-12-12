"""Test plan: probes and settings. Replace each `pytest.skip`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_settings_missing_api_key_fails_at_startup() -> None:
    pytest.skip(TODO)


def test_settings_repr_hides_api_key() -> None:
    pytest.skip(TODO)


def test_startupz_fails_until_config_loaded() -> None:
    pytest.skip(TODO)


def test_readyz_fails_when_own_dependency_check_fails() -> None:
    pytest.skip(TODO)


def test_readyz_does_not_call_the_llm_provider() -> None:
    """Hint: a FakeStreamer that records calls; /readyz must leave it at zero."""
    pytest.skip(TODO)


def test_livez_stays_200_when_provider_is_down() -> None:
    pytest.skip(TODO)


def test_readyz_stays_200_when_provider_is_down() -> None:
    pytest.skip(TODO)


def test_readyz_fails_once_draining() -> None:
    pytest.skip(TODO)
