"""Tools for the researcher. Real adapters are yours; the fakes here are test infrastructure."""

from __future__ import annotations

from typing import Protocol

from research_system.models import Source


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
    """Real web search adapter (any provider). Implement `search`; never used by default tests."""

    async def search(self, query: str) -> list[Source]:
        raise NotImplementedError
