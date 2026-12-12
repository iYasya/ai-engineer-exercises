"""Anthropic Messages API (`anthropic` SDK). Implement `complete`."""

from __future__ import annotations

from collections.abc import Sequence

from anthropic import AsyncAnthropic

from chat_service.models import ChatMessage, ProviderReply


class AnthropicProvider:
    name = "anthropic"

    def __init__(self, client: AsyncAnthropic, model: str, effort: str = "low") -> None:
        self.client = client
        self.model = model
        self.effort = effort  # from `Settings.anthropic_effort`

    async def complete(
        self, system: str, messages: Sequence[ChatMessage], *, max_tokens: int
    ) -> ProviderReply:
        """`client.messages.create(...)` with model, system, messages, max_tokens and
        `output_config={"effort": self.effort}`.

        Opus 5.5 always thinks and thinking counts toward `max_tokens`; do not send `temperature`.

        Text = the concatenated `text` blocks of `content`; usage from `usage.input_tokens` /
        `usage.output_tokens`; `truncated` when `stop_reason == "max_tokens"`.
        """
        raise NotImplementedError
