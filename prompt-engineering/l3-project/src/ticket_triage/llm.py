"""The model behind one small interface. Implement `AnthropicLLM.complete`."""

from __future__ import annotations

from typing import Protocol

from anthropic import AsyncAnthropic

from ticket_triage.config import MAX_TOKENS, MODEL


class LLM(Protocol):
    async def complete(self, prompt: str, *, max_tokens: int = MAX_TOKENS) -> str:
        """Send one user message, return the reply text."""
        ...


class AnthropicLLM:
    def __init__(self, client: AsyncAnthropic, model: str = MODEL) -> None:
        self.client = client
        self.model = model

    async def complete(self, prompt: str, *, max_tokens: int = MAX_TOKENS) -> str:
        """One `messages.create` with `output_config={"effort": EFFORT}`, no `temperature`.

        Thinking is adaptive and counts toward `max_tokens`. Return the concatenated `text`
        blocks. When `stop_reason == "max_tokens"`, raise `AnswerFormatError` instead of
        returning the cut-off text.
        """
        raise NotImplementedError
