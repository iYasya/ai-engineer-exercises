"""`VectorStore` over PostgreSQL + pgvector (asyncpg). Integration tests only."""

from __future__ import annotations

from collections.abc import Sequence

import asyncpg

from rag_service.models import Chunk, Principal, ScoredChunk, SourceDocument


class PgVectorStore:
    def __init__(self, pool: asyncpg.Pool, *, dimension: int) -> None:
        raise NotImplementedError

    async def init_schema(self) -> None:
        """Apply `sql/schema.sql` (idempotent) and register the pgvector codec on connections."""
        raise NotImplementedError

    async def upsert_document(
        self, doc: SourceDocument, chunks: Sequence[Chunk], embeddings: Sequence[Sequence[float]]
    ) -> None:
        """One transaction: delete old chunks, upsert the document row, insert new chunks."""
        raise NotImplementedError

    async def delete_document(self, doc_id: str) -> int:
        raise NotImplementedError

    async def get_content_hash(self, doc_id: str) -> str | None:
        raise NotImplementedError

    async def search(
        self, embedding: Sequence[float], *, k: int, principal: Principal
    ) -> list[ScoredChunk]:
        """`ORDER BY embedding <=> $1 LIMIT k` with the ACL predicate in the same WHERE;
        score = 1 - cosine distance. Parameterised SQL only."""
        raise NotImplementedError

    async def count_chunks(self) -> int:
        raise NotImplementedError
