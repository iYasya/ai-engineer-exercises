"""The travel assistant: thread history + context policy + long-term memory."""

from __future__ import annotations

from travel_memory.context import ContextBuilder
from travel_memory.extraction import FactExtractor
from travel_memory.models import ContextBudget
from travel_memory.protocols import ChatModel, MemoryStore, ThreadStore

SYSTEM_PROMPT = "You are a travel agency assistant. Use the client's stored preferences."


class TravelAgent:
    def __init__(
        self,
        model: ChatModel,
        threads: ThreadStore,
        memories: MemoryStore,
        context: ContextBuilder,
        extractor: FactExtractor,
        budget: ContextBudget,
    ) -> None:
        self._model = model
        self._threads = threads
        self._memories = memories
        self._context = context
        self._extractor = extractor
        self._budget = budget

    def reply(self, user_id: str, thread_id: str, text: str) -> str:
        """One turn: load the thread, retrieve the top-5 memories for `text` and add them to the
        system prompt, build a context within `budget`, call the model, append the user message
        and the answer to the store, return the answer. A fresh `TravelAgent` on the same
        database continues the same thread."""
        raise NotImplementedError

    def end_session(self, user_id: str, thread_id: str) -> int:
        """Extract facts from the thread and upsert them with `source_thread_id=thread_id`.
        Returns the number of facts written."""
        raise NotImplementedError

    def forget_me(self, user_id: str) -> int:
        """Delete everything stored about the user; return the number of rows removed."""
        raise NotImplementedError
