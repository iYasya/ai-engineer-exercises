"""Pick a provider by config. Implement `build_provider`."""

from __future__ import annotations

from chat_service.config import Settings
from chat_service.providers.base import ChatProvider


def build_provider(settings: Settings) -> ChatProvider:
    """Return the provider named by `settings.provider`, with its SDK async client.

    Raise `ValueError` when its API key or model is not set.
    """
    raise NotImplementedError


__all__ = ["ChatProvider", "build_provider"]
