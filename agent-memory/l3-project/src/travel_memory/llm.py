"""The real `ChatModel` adapter over the Anthropic Messages API (used only by `live` tests)."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Literal

from anthropic import Anthropic

from travel_memory.config import CHAT_MODEL
from travel_memory.models import Message

Effort = Literal["low", "medium", "high", "xhigh", "max"]


class AnthropicChatModel:
    """`ChatModel` backed by `client.messages.create`; the client is injected, never created.
    The default model is `CHAT_MODEL` (Opus, for the assistant); build the summariser and the
    fact extractor with `model=SUMMARIZER_MODEL` (Haiku, bulk roles) from `config.py`.

    On `claude-opus-5-5` thinking is always on (it cannot be disabled) and its tokens count
    toward `max_tokens`, so keep `max_tokens` large (~16000) and steer depth and cost with
    `effort`, sent as `output_config={"effort": ...}` (the model's default is "medium"). Do not
    send `temperature`: current models reject it."""

    def __init__(
        self,
        client: Anthropic,
        model: str = CHAT_MODEL,
        max_tokens: int = 16_000,
        effort: Effort = "medium",
    ) -> None:
        self._client = client
        self._model = model
        self._max_tokens = max_tokens
        self._effort = effort

    def complete(self, system: str, messages: Sequence[Message]) -> str:
        """Send `system` as the top-level `system` parameter and `messages` as the conversation.
        `Role.SYSTEM` messages (e.g. a running summary) are merged into `system`, or sent as a
        mid-conversation `{"role": "system"}` message (it must follow a user message and cannot
        be first); `Role.TOOL` messages become user-side text (or
        `tool_result` blocks if you keep tool ids). Returns the joined text blocks of the reply
        (thinking blocks are skipped); a reply with no text raises `ValueError`, and so does
        `stop_reason` "max_tokens" or "refusal"."""
        raise NotImplementedError
