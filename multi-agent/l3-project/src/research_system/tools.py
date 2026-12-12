"""Tools for the researcher. Real adapters are yours; the fakes here are test infrastructure."""

from __future__ import annotations

from typing import Protocol

from anthropic import AsyncAnthropic

from research_system.config import SEARCH_MODEL
from research_system.models import Source, Usage


class SearchTool(Protocol):
    async def search(self, query: str) -> list[Source]:
        """Matching sources, best first. Raises `ToolError` on failure."""
        ...


class ToolError(Exception):
    """A tool failed; the agent loop reports it to the model as a tool result."""


class FakeDocumentSearch:
    """Seeded in-memory corpus; matches by lowercase substring. `fail_next(n)` makes the next
    n searches raise `ToolError` (test infrastructure, already working)."""

    def __init__(self, sources: list[Source]) -> None:
        self.sources = sources
        self.queries: list[str] = []
        self._failures = 0

    def fail_next(self, n: int = 1) -> None:
        self._failures = n

    async def search(self, query: str) -> list[Source]:
        self.queries.append(query)
        if self._failures > 0:
            self._failures -= 1
            raise ToolError("search backend unavailable")
        needle = query.lower()
        return [s for s in self.sources if needle in s.title.lower()]


class WebSearch:
    """The web search tool of the researcher: the Anthropic `web_search` server tool
    (`web_search_20260318`), run by one Messages call per query with `SEARCH_MODEL` (Haiku, a bulk
    role). The call sets `max_uses` and reads the results from the `web_search_tool_result` blocks
    of the reply (a failed search is an error object, not a list: a `ToolError`). Source ids are
    `web:<sha1 of url>`.

    Web search is billed per search ($10 per 1,000) on top of tokens: add each call's
    `usage.input_tokens`, `usage.output_tokens` and `usage.server_tool_use.web_search_requests`
    to `usage` (`Usage.web_searches`), and the researcher's runner adds `usage` to its step so
    that `Budget` counts both. The inner call runs on `SEARCH_MODEL`, so price its tokens with
    that model's `Pricing`, not the agents'. Never used by the default tests."""

    def __init__(
        self, client: AsyncAnthropic, model: str = SEARCH_MODEL, max_uses: int = 5
    ) -> None:
        self.client = client
        self.model = model
        self.max_uses = max_uses
        self.usage = Usage()  # inner-call tokens and searches, summed over all queries

    async def search(self, query: str) -> list[Source]:
        raise NotImplementedError
