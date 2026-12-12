"""Transport-independent business logic: the same `BookingAgent` serves WebRTC and Twilio."""

from __future__ import annotations

from collections.abc import AsyncIterator, Sequence
from typing import Literal, Protocol

from anthropic import AsyncAnthropic

from booking_voice.bookings import BookingStore
from booking_voice.history import ConversationHistory
from booking_voice.models import ToolCall, ToolResult
from booking_voice.settings import CHAT_MODEL


class ChatModel(Protocol):
    """The LLM behind the agent (chained mode). Tests use a scripted fake."""

    def stream_reply(
        self, history: ConversationHistory, tool_results: Sequence[ToolResult] = ()
    ) -> AsyncIterator[str | ToolCall]:
        """Yield reply text deltas and `ToolCall`s for the current turn.

        After the agent has run the yielded tool calls it calls `stream_reply` again with their
        `tool_results` (in call order) to continue the same turn; an empty `tool_results` starts
        a new turn from `history`."""
        ...


class AnthropicChatModel:
    """Real `ChatModel` over the Claude Messages API (used by `live` tests only).

    Model: `settings.CHAT_MODEL`, `claude-opus-5-5` by default because this is the quality-critical
    role; a faster model (`claude-haiku-5-5`) can be set via `BOOKING_CHAT_MODEL` to fit the latency
    budget. The request rules below hold for both: adaptive thinking is on by default and counts
    toward `max_tokens`, depth goes through `effort`, and sampling params are rejected.

    Contract for `stream_reply`: build `messages` from `history.items` (assistant items carry
    only the heard text), declare the three booking tools with `strict: true` and leave
    `tool_choice` on auto (forced `any`/`tool` is rejected on `claude-opus-5-5`), never send
    `temperature`/`top_p` (rejected), stream with `client.messages.stream(...,
    max_tokens=max_tokens, output_config={"effort": effort})`, yield text deltas as they arrive
    and one `ToolCall` per completed `tool_use` block. Keep the turn's assistant content so the
    next call can append the `tool_result` blocks. `stop_reason == "refusal"` raises
    `RuntimeError`."""

    def __init__(
        self,
        client: AsyncAnthropic,
        system: str,
        model: str = CHAT_MODEL,
        max_tokens: int = 16000,
        effort: Literal["low", "medium", "high"] = "low",
    ) -> None:
        raise NotImplementedError

    def stream_reply(
        self, history: ConversationHistory, tool_results: Sequence[ToolResult] = ()
    ) -> AsyncIterator[str | ToolCall]:
        raise NotImplementedError


class BookingAgent:
    def __init__(self, model: ChatModel, store: BookingStore, history: ConversationHistory) -> None:
        self.model = model
        self.store = store
        self.history = history

    def handle_user_text(self, text: str) -> AsyncIterator[str]:
        """Add the user item to history and yield the agent's reply deltas (the assistant
        item is added by `CallSession`, which knows how much audio was sent and heard).

        Runs the tool loop: text deltas from the model are yielded; each `ToolCall` is executed
        against the store and its `ToolResult` (an error result for an unknown tool, bad
        arguments, `SlotTakenError` or `KeyError`) goes to the next `stream_reply` call until the
        model yields no more calls. Tools: `check_free_slots` (2-3 s; before running it the agent
        yields a short "let me check" phrase and stays interruptible; `CallSession` measures the
        silent gap), `book_slot`, `cancel_booking`. A cancelled reply must not leave a booking
        half-done. Must not know which transport delivered the text."""
        raise NotImplementedError
