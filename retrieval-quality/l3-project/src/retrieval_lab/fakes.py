"""Deterministic test infrastructure (already working): no network, no model downloads."""

from __future__ import annotations

import math
import re
import zlib
from collections.abc import Sequence

from retrieval_lab.models import Chunk, Filters

_TOKEN = re.compile(r"[a-z0-9_]+")


def tokens(text: str) -> list[str]:
    return _TOKEN.findall(text.lower())


class HashEmbedder:
    """Bag-of-words hashing embedder: similar vocabulary -> similar vector."""

    def __init__(self, dim: int = 64) -> None:
        self.dim = dim
        self.calls = 0

    async def embed(self, texts: Sequence[str]) -> list[list[float]]:
        self.calls += 1
        out: list[list[float]] = []
        for text in texts:
            vec = [0.0] * self.dim
            for tok in tokens(text):
                vec[zlib.crc32(tok.encode()) % self.dim] += 1.0
            norm = math.sqrt(sum(x * x for x in vec)) or 1.0
            out.append([x / norm for x in vec])
        return out


class InMemoryChunkStore:
    """Cosine for dense, term-overlap count for keyword; both filter before ranking."""

    def __init__(self, chunks: Sequence[Chunk], vectors: Sequence[Sequence[float]]) -> None:
        self._rows = list(zip(chunks, vectors, strict=True))

    @classmethod
    async def build(cls, chunks: Sequence[Chunk], embedder: HashEmbedder) -> InMemoryChunkStore:
        return cls(chunks, await embedder.embed([c.text for c in chunks]))

    def _allowed(self, chunk: Chunk, filters: Filters) -> bool:
        if chunk.tenant_id != filters.tenant_id:
            return False
        return filters.categories is None or chunk.category in filters.categories

    async def dense_search(
        self, vector: Sequence[float], filters: Filters, limit: int
    ) -> list[tuple[Chunk, float]]:
        scored = [
            (c, sum(a * b for a, b in zip(vector, v, strict=True)))
            for c, v in self._rows
            if self._allowed(c, filters)
        ]
        return sorted(scored, key=lambda p: (-p[1], p[0].chunk_id))[:limit]

    async def keyword_search(
        self, query: str, filters: Filters, limit: int
    ) -> list[tuple[Chunk, float]]:
        q = set(tokens(query))
        scored = [
            (c, float(len(q & set(tokens(c.text)))))
            for c, _ in self._rows
            if self._allowed(c, filters)
        ]
        hits = [p for p in scored if p[1] > 0]
        return sorted(hits, key=lambda p: (-p[1], p[0].chunk_id))[:limit]


class OverlapReranker:
    """Scores a chunk by the fraction of query tokens it contains."""

    async def rerank(self, query: str, chunks: Sequence[Chunk]) -> list[float]:
        q = set(tokens(query)) or {""}
        return [len(q & set(tokens(c.text))) / len(q) for c in chunks]


class ScriptedTextModel:
    """Returns the scripted replies in order and records every call."""

    def __init__(self, replies: Sequence[str]) -> None:
        self._replies = list(replies)
        self.calls: list[tuple[str, str]] = []

    async def complete(self, system: str, user: str) -> str:
        self.calls.append((system, user))
        return self._replies.pop(0)
