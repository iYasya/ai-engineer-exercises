"""The chat use case. Implement `send`."""

from __future__ import annotations

import uuid

from chat_service.models import ChatTurn
from chat_service.providers.base import ChatProvider
from chat_service.store import ConversationStore


class ChatService:
    def __init__(
        self, provider: ChatProvider, store: ConversationStore, *, system: str, max_tokens: int
    ) -> None:
        self.provider = provider
        self.store = store
        self.system = system
        self.max_tokens = max_tokens

    async def send(self, conversation_id: uuid.UUID | None, text: str) -> ChatTurn:
        """Start a conversation when `conversation_id` is None, otherwise restore its history;
        call the provider with history + the new message; save the exchange and usage.

        Nothing is saved when the provider call fails — not even a new conversation, so create
        it only after the provider succeeds.
        """
        raise NotImplementedError
