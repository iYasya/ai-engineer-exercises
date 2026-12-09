"""The model behind one small interface. Implement `AnthropicLLM.complete`."""

from __future__ import annotations

from typing import Protocol

from anthropic import AsyncAnthropic


class LLM(Protocol):
    async def complete(self, prompt: str, *, max_tokens: int = 512) -> str:
        """Send one user message, return the reply text."""
        ...


class AnthropicLLM:
    def __init__(self, client: AsyncAnthropic, model: str = "claude-opus-5-5") -> None:
        self.client = client
        self.model = model

    async def complete(self, prompt: str, *, max_tokens: int = 512) -> str:
        raise NotImplementedError
