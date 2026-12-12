"""Pick a provider by config. Implement `build_provider`."""

from __future__ import annotations

from chat_service.config import Settings
from chat_service.providers.base import ChatProvider


def build_provider(settings: Settings) -> ChatProvider:
    """Return the provider named by `settings.provider`, with its SDK async client
    (the OpenAI client gets `base_url=settings.openai_base_url`, so Ollama works unchanged; the
    Anthropic provider gets `settings.anthropic_effort`).

    Raise `ValueError` when the model is not set, or the API key is not set. Exception: with
    `openai_base_url` set (Ollama), a missing key is allowed and a placeholder such as "ollama"
    is passed, because the OpenAI client requires one and Ollama ignores it.
    """
    raise NotImplementedError


__all__ = ["ChatProvider", "build_provider"]
