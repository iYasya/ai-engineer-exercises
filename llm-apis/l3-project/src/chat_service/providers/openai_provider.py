"""OpenAI Chat Completions (`openai` SDK). Implement `complete`."""

from __future__ import annotations

from collections.abc import Sequence

from openai import AsyncOpenAI

from chat_service.models import ChatMessage, ProviderReply


class OpenAIProvider:
    name = "openai"

    def __init__(self, client: AsyncOpenAI, model: str) -> None:
        self.client = client
        self.model = model

    async def complete(
        self, system: str, messages: Sequence[ChatMessage], *, max_tokens: int
    ) -> ProviderReply:
        """`client.chat.completions.create(...)` with the system prompt as the first message.

        Usage from `usage.prompt_tokens` / `usage.completion_tokens`;
        `truncated` when `choices[0].finish_reason == "length"`.
        """
        raise NotImplementedError
