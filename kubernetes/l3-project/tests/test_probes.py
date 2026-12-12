"""Test plan: probes and settings. Replace each `pytest.skip`.

Drive the app with `httpx2.AsyncClient(transport=httpx2.ASGITransport(app=app),
base_url="http://test")` in async tests (`asyncio_mode = "auto"`). Starlette's `TestClient` needs
the `httpx` package, which is not installed here."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_settings_missing_api_key_fails_at_startup_for_the_anthropic_provider_only() -> None:
    """`LLM_PROVIDER=anthropic` without a key raises `ValidationError`; `fake` needs no key."""
    pytest.skip(TODO)


def test_build_streamer_selects_scripted_streamer_for_the_fake_provider() -> None:
    pytest.skip(TODO)


def test_scripted_streamer_yields_tokens_with_a_delay() -> None:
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
