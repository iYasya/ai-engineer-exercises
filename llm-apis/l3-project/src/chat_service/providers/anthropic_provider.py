"""Anthropic Messages API (`anthropic` SDK). Implement `complete`."""

from __future__ import annotations

from collections.abc import Sequence

from anthropic import AsyncAnthropic

from chat_service.models import ChatMessage, ProviderReply


class AnthropicProvider:
    name = "anthropic"

    def __init__(self, client: AsyncAnthropic, model: str) -> None:
        self.client = client
        self.model = model

    async def complete(
        self, system: str, messages: Sequence[ChatMessage], *, max_tokens: int
    ) -> ProviderReply:
        """`client.messages.create(model, system, messages, max_tokens)`.

        Text = the concatenated `text` blocks of `content`; usage from `usage.input_tokens` /
        `usage.output_tokens`; `truncated` when `stop_reason == "max_tokens"`.
        """
        raise NotImplementedError
