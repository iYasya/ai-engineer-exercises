"""Test infrastructure, already working: an exact NumPy store with the `VectorStore` contract."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np

from vector_search.models import EMBEDDING_DIM, Chunk, SearchHit


class InMemoryVectorStore:
    """Brute-force cosine search over a list. Use it as the reference store in unit tests."""

    def __init__(self, dim: int = EMBEDDING_DIM) -> None:
        """`dim` defaults to the production 1536; unit tests pass a small one (see `conftest`)."""
        self.dim = dim
        self.chunks: list[Chunk] = []

    def add(self, chunks: Sequence[Chunk]) -> None:
        for chunk in chunks:
            if len(chunk.embedding) != self.dim:
                raise ValueError(f"expected {self.dim} dimensions, got {len(chunk.embedding)}")
        self.chunks.extend(chunks)

    def search(
        self,
        vector: Sequence[float],
        *,
        tenant_id: str,
        doc_types: Sequence[str] | None,
        k: int,
    ) -> list[SearchHit]:
        rows = [
            c
            for c in self.chunks
            if c.tenant_id == tenant_id and (doc_types is None or c.doc_type in doc_types)
        ]
        if not rows:
            return []
        matrix = np.array([c.embedding for c in rows], dtype=np.float64)
        query = np.asarray(vector, dtype=np.float64)
        norms = np.linalg.norm(matrix, axis=1) * np.linalg.norm(query)
        # A zero vector has no direction: treat its similarity as 0 instead of NaN.
        sims = np.divide(matrix @ query, norms, out=np.zeros(len(rows)), where=norms > 0)
        order = sorted(range(len(rows)), key=lambda i: (1.0 - sims[i], str(rows[i].id)))[:k]
        return [
            SearchHit(
                id=rows[i].id,
                doc_type=rows[i].doc_type,
                content=rows[i].content,
                distance=float(1.0 - sims[i]),
            )
            for i in order
        ]
