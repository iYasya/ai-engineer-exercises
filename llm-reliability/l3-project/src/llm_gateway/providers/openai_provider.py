"""OpenAI adapter. Implement both methods."""

from __future__ import annotations

from collections.abc import AsyncIterator

from openai import AsyncOpenAI

from llm_gateway.config import Timeouts
from llm_gateway.models import ChatRequest, ChatResponse, StreamChunk


class OpenAIProvider:
    name = "openai"

    def __init__(self, client: AsyncOpenAI) -> None:
        self.client = client

    async def complete(self, request: ChatRequest, model: str, timeouts: Timeouts) -> ChatResponse:
        """`chat.completions.create` with the same error mapping as the Anthropic adapter."""
        raise NotImplementedError

    def stream(
        self, request: ChatRequest, model: str, timeouts: Timeouts
    ) -> AsyncIterator[StreamChunk]:
        """`stream=True` with `stream_options={"include_usage": True}`; usage on the last chunk."""
        raise NotImplementedError
