"""Context policy: keep the prompt inside a token budget."""

from __future__ import annotations

from collections.abc import Sequence

from travel_memory.models import ContextBudget, Message
from travel_memory.protocols import ChatModel, TokenCounter


class ContextBuilder:
    """Builds the list of messages sent to the model from the full thread history."""

    def __init__(self, counter: TokenCounter, summarizer: ChatModel) -> None:
        self._counter = counter
        self._summarizer = summarizer

    def truncate(self, history: Sequence[Message], budget: ContextBudget) -> list[Message]:
        """Baseline: keep the `system` messages and as many of the newest turns as fit in
        `budget.max_tokens`. Never returns a context over the budget, never drops `system`."""
        raise NotImplementedError

    def summarize(
        self, history: Sequence[Message], budget: ContextBudget, previous_summary: str = ""
    ) -> tuple[list[Message], str]:
        """If `history` fits the budget return it unchanged. Otherwise keep `system` and the last
        `budget.keep_last` turns verbatim and fold everything older, plus `previous_summary`, into
        one running summary message placed right after `system`. Returns `(context, summary)`.
        The context (summary included) must be within `budget.max_tokens`."""
        raise NotImplementedError

    def clear_tool_results(self, history: Sequence[Message], keep_last: int) -> list[Message]:
        """Replace the content of every `Role.TOOL` message older than the last `keep_last`
        messages with a stub like `[search_orders: 42 rows, cleared]` (tool name plus a size
        hint). Returns copies: the stored history is not modified. Token counts are recomputed."""
        raise NotImplementedError
