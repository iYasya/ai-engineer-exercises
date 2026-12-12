"""PostgreSQL + pgvector implementation of `ChunkStore` (integration tests only)."""

from __future__ import annotations

from collections.abc import Sequence

from retrieval_lab.models import Chunk, Filters


class PgChunkStore:
    """Schema in `sql/schema.sql`. Needs the `pg` extra and the compose database."""

    def __init__(self, dsn: str) -> None:
        raise NotImplementedError

    async def dense_search(
        self, vector: Sequence[float], filters: Filters, limit: int
    ) -> list[tuple[Chunk, float]]:
        """`ORDER BY embedding <=> $1` with `WHERE tenant_id = ... AND category = ANY(...)` in the
        same statement (not post-filtered). Score = cosine similarity."""
        raise NotImplementedError

    async def keyword_search(
        self, query: str, filters: Filters, limit: int
    ) -> list[tuple[Chunk, float]]:
        """`websearch_to_tsquery` over the GIN-indexed `tsvector`, ranked by `ts_rank_cd`,
        with the same filters in the same statement."""
        raise NotImplementedError

    async def add(self, chunks: Sequence[Chunk], vectors: Sequence[Sequence[float]]) -> None:
        raise NotImplementedError
