"""Protocols for everything external. Real implementations are integration/live only."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

from retrieval_lab.models import Chunk, Filters


class Embedder(Protocol):
    async def embed(self, texts: Sequence[str]) -> list[list[float]]: ...


class ChunkStore(Protocol):
    """Both searches apply `filters` inside the query itself, never after fetching.
    Each returns `(chunk, branch_score)` pairs ordered best first, at most `limit`."""

    async def dense_search(
        self, vector: Sequence[float], filters: Filters, limit: int
    ) -> list[tuple[Chunk, float]]: ...

    async def keyword_search(
        self, query: str, filters: Filters, limit: int
    ) -> list[tuple[Chunk, float]]: ...


class Reranker(Protocol):
    async def rerank(self, query: str, chunks: Sequence[Chunk]) -> list[float]:
        """One relevance score per input chunk, in input order."""
        ...


class TextModel(Protocol):
    """Minimal LLM port used by query rewriting."""

    async def complete(self, system: str, user: str) -> str: ...
