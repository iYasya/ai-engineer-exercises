"""The interface each provider adapter implements."""

from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Protocol

from llm_gateway.config import Timeouts
from llm_gateway.models import ChatRequest, ChatResponse, StreamChunk


class Provider(Protocol):
    name: str

    async def complete(self, request: ChatRequest, model: str, timeouts: Timeouts) -> ChatResponse:
        """One attempt. Raise only `GatewayError` subclasses (map SDK errors)."""
        ...

    def stream(
        self, request: ChatRequest, model: str, timeouts: Timeouts
    ) -> AsyncIterator[StreamChunk]:
        """One attempt. Raise `StreamBroken` if the stream ends without its final event."""
        ...
