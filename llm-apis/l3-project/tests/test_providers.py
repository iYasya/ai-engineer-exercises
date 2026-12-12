"""Test plan: provider adapters with a mocked SDK client (`AsyncMock` on `messages.create` /
`chat.completions.create` returning SDK model objects). Replace each `pytest.skip`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_anthropic_maps_text_usage_and_model() -> None:
    pytest.skip(TODO)


def test_anthropic_max_tokens_stop_is_truncated() -> None:
    pytest.skip(TODO)


def test_anthropic_sends_system_separately_from_messages() -> None:
    pytest.skip(TODO)


def test_openai_maps_text_usage_and_model() -> None:
    pytest.skip(TODO)


def test_openai_length_finish_is_truncated() -> None:
    pytest.skip(TODO)


def test_openai_sends_system_as_first_message() -> None:
    pytest.skip(TODO)


def test_build_provider_picks_by_config() -> None:
    pytest.skip(TODO)


def test_build_provider_without_key_or_model_raises() -> None:
    pytest.skip(TODO)


def test_openai_base_url_setting_reaches_the_client() -> None:
    """With CHAT_OPENAI_BASE_URL set (Ollama), build_provider's client uses that base URL."""
    pytest.skip(TODO)
