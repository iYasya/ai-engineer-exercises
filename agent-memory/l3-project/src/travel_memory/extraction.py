"""Long-term fact extraction after a session."""

from __future__ import annotations

from collections.abc import Sequence

from travel_memory.models import Fact, Message
from travel_memory.protocols import ChatModel


class FactExtractor:
    """Asks the model for structured facts about the client (preferences, constraints)."""

    def __init__(self, model: ChatModel) -> None:
        self._model = model

    def extract(self, history: Sequence[Message]) -> list[Fact]:
        """Parse the model's JSON answer into `Fact`s. Facts get a stable `key` (a slot such as
        `seat_preference`) so a changed preference lands on the same key. Malformed model output
        raises `ValueError`; an empty session returns `[]` without calling the model."""
        raise NotImplementedError
