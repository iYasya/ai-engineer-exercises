"""Ports to external services. Tests use deterministic fakes (`tests/fakes.py`); the real
adapters (pgvector, Anthropic, a real embedding model) are written against these."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol

from rag_service.models import Chunk, Principal, ScoredChunk, SourceDocument, Usage


class Embedder(Protocol):
    @property
    def dimension(self) -> int: ...

    async def embed(self, texts: Sequence[str]) -> list[list[float]]:
        """One vector per text, same order, length `dimension`."""
        ...


class Reranker(Protocol):
    async def rerank(self, query: str, candidates: Sequence[ScoredChunk]) -> list[ScoredChunk]:
        """Same chunks re-scored in 0..1 relevance to `query`, best first."""
        ...


class VectorStore(Protocol):
    async def upsert_document(
        self,
        doc: SourceDocument,
        chunks: Sequence[Chunk],
        embeddings: Sequence[Sequence[float]],
    ) -> None:
        """Replace all chunks of `doc.doc_id` atomically (no window with half old, half new)."""
        ...

    async def delete_document(self, doc_id: str) -> int:
        """Remove the document and its chunks; return the number of chunks removed (0 if absent)."""
        ...

    async def get_content_hash(self, doc_id: str) -> str | None: ...

    async def search(
        self, embedding: Sequence[float], *, k: int, principal: Principal
    ) -> list[ScoredChunk]:
        """Top-k by cosine similarity among chunks of documents `principal` may read, best first.
        The permission filter belongs in the query itself, not applied after the top-k."""
        ...

    async def count_chunks(self) -> int: ...


@dataclass(frozen=True, slots=True)
class Generation:
    text: str  # answer with `[chunk_id]` markers
    usage: Usage


class Generator(Protocol):
    async def generate(self, question: str, context: Sequence[ScoredChunk]) -> Generation:
        """Answer only from `context`; say so when the context is insufficient."""
        ...
