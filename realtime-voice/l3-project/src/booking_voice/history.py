"""Conversation history that keeps only what the user actually heard."""

from __future__ import annotations

from booking_voice.models import HistoryItem


class ConversationHistory:
    def __init__(self) -> None:
        self.items: list[HistoryItem] = []

    def add_user(self, item_id: str, text: str) -> None:
        raise NotImplementedError

    def add_assistant(self, item_id: str, text: str, audio_total_ms: int) -> None:
        raise NotImplementedError

    def truncate_to_played(self, item_id: str, played_ms: int) -> HistoryItem:
        """Cut the assistant item to the text that fits `played_ms` of its audio (proportional by
        `audio_total_ms`, cut at a word boundary), set `played_ms`, and return the item.

        Raises KeyError for an unknown id and ValueError if the item is not an assistant item or
        `played_ms` is negative. `played_ms` >= `audio_total_ms` leaves the text unchanged;
        `played_ms == 0` leaves empty text. Idempotent for the same arguments."""
        raise NotImplementedError

    def heard_text(self) -> str:
        """All assistant text the user heard, in order; what the model may 'remember'."""
        raise NotImplementedError
