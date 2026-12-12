"""The real `DraftModel` on the Anthropic streaming Messages API (used by the live test)."""

from __future__ import annotations

from collections.abc import AsyncIterator, Sequence
from typing import Literal

from anthropic import AsyncAnthropic

from reply_drafter.config import DRAFT_MODEL
from reply_drafter.models import Source, Ticket


class AnthropicDraftModel:
    """Implements `DraftModel` with `client.messages.stream(...)`."""

    def __init__(
        self,
        client: AsyncAnthropic,
        *,
        model: str = DRAFT_MODEL,
        max_tokens: int = 16000,
        effort: Literal["low", "medium", "high", "xhigh", "max"] = "low",
        request_timeout_s: float = 30.0,
    ) -> None:
        self.client = client
        self.model = model
        self.max_tokens = max_tokens
        self.effort = effort
        self.request_timeout_s = request_timeout_s

    def stream(self, ticket: Ticket, sources: Sequence[Source]) -> AsyncIterator[str]:
        """Yield the draft text chunk by chunk (`stream.text_stream`).

        The prompt holds the ticket and the numbered sources, and asks for a reply grounded only
        in them. Open the stream with `async with` inside an async generator, so `aclose()` or
        task cancellation exits the context manager and closes the HTTP response (Stop).
        The model id comes from `config.DRAFT_MODEL` (`claude-opus-5-5`: the draft is the main
        answer role, where quality matters). On Opus 5.5 thinking is always on and counts toward
        `max_tokens`; pass
        `output_config={"effort": self.effort}` and no `temperature` (rejected with 400).
        Thinking arrives before any text: that wait is the UI's WAITING state.

        Errors: `anthropic.APITimeoutError` -> `ProviderTimeout`; a final message with
        `stop_reason == "refusal"` (it can arrive after some text) -> `ProviderRefusal`.
        Other API errors propagate.
        """
        raise NotImplementedError
