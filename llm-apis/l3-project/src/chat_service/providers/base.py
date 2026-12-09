"""The one interface calling code depends on."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

from chat_service.models import ChatMessage, ProviderReply


class ChatProvider(Protocol):
    name: str

    async def complete(
        self, system: str, messages: Sequence[ChatMessage], *, max_tokens: int
    ) -> ProviderReply:
        """Send the whole history (oldest first) and return the reply with usage."""
        ...
