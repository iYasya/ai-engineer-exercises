"""Anthropic adapter. Implement both methods."""

from __future__ import annotations

from collections.abc import AsyncIterator

from anthropic import AsyncAnthropic

from llm_gateway.config import Timeouts
from llm_gateway.models import ChatRequest, ChatResponse, StreamChunk


class AnthropicProvider:
    name = "anthropic"

    def __init__(self, client: AsyncAnthropic) -> None:
        self.client = client

    async def complete(self, request: ChatRequest, model: str, timeouts: Timeouts) -> ChatResponse:
        """`messages.create` with `max_retries=0` on the client (the gateway retries) and the
        timeouts mapped; `request.effort`, when set, goes into `output_config={"effort": ...}`
        and no `temperature` is sent (Claude 5.5 models reject it).
        `RateLimitError` → `RateLimited(retry_after)`, `InternalServerError` and
        `APIConnectionError` → `ProviderUnavailable`, `APITimeoutError` → `ProviderTimeout`,
        other `APIStatusError` → `InvalidRequest`.

        Mind the class hierarchy: catch `APITimeoutError` before its base `APIConnectionError`,
        and check `RateLimitError` subclasses — a spend or quota limit is also a 429 but will not
        clear with a retry."""
        raise NotImplementedError

    def stream(
        self, request: ChatRequest, model: str, timeouts: Timeouts
    ) -> AsyncIterator[StreamChunk]:
        """`messages.stream`; text deltas as chunks, the final chunk after `message_stop`."""
        raise NotImplementedError
