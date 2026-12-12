"""Storage behind the endpoint: the `VectorStore` protocol and the PostgreSQL implementation."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

from vector_search.models import Chunk, SearchHit


class VectorStore(Protocol):
    def add(self, chunks: Sequence[Chunk]) -> None:
        """Insert chunks. Raises `ValueError` on a wrong embedding dimension."""
        ...

    def search(
        self,
        vector: Sequence[float],
        *,
        tenant_id: str,
        doc_types: Sequence[str] | None,
        k: int,
    ) -> list[SearchHit]:
        """Top-k by cosine distance, nearest first, ties broken by id.

        Contract: only chunks of `tenant_id` (and of one of `doc_types` when given) are returned,
        and exactly `k` hits when that many matching chunks exist. Fewer rows only when the
        tenant/type slice really holds fewer than `k`.
        """
        ...


class PgVectorStore:
    """`VectorStore` over PostgreSQL with pgvector. Unit tests never build it."""

    def __init__(self, dsn: str, *, ef_search: int = 100) -> None:
        """Open a psycopg connection and call `pgvector.psycopg.register_vector` on it (add
        `psycopg-pool` as a dependency if you want a pool). `ef_search` is applied as
        `SET hnsw.ef_search` for every query."""
        raise NotImplementedError

    def add(self, chunks: Sequence[Chunk]) -> None:
        """Bulk insert (use `COPY` for large batches, see `pgvector.psycopg.register_vector`)."""
        raise NotImplementedError

    def search(
        self,
        vector: Sequence[float],
        *,
        tenant_id: str,
        doc_types: Sequence[str] | None,
        k: int,
    ) -> list[SearchHit]:
        """Filtered `ORDER BY embedding <=> %s LIMIT k` with the `VectorStore.search` contract.

        The filter is applied after the HNSW traversal, so a selective tenant can return fewer
        than `k` rows. Make it return exactly `k` (iterative scan, partial index, exact fallback
        for small tenants: your choice) and say which one in the README or a docstring.
        The operator must be `<=>` so the `vector_cosine_ops` index is used.
        """
        raise NotImplementedError

    def close(self) -> None:
        raise NotImplementedError
