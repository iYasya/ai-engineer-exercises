"""Vector storage. `InMemoryStore` is a working brute-force reference for tests; `PgVectorStore`
is yours (PostgreSQL + pgvector, `integration` tests only)."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

import numpy as np

from catalog_search.models import Hit, Modality, Vector

SCHEMA_SQL = """
-- TODO: CREATE EXTENSION vector; one table per modality (image / caption) with
-- product_id, embedding vector(dim) and an HNSW index using vector_cosine_ops.
-- The dimension differs between the CLIP space and the caption text-embedding space.
"""


class VectorStore(Protocol):
    def add(self, modality: Modality, product_id: str, vector: Vector) -> None:
        """Inserts or replaces the vector of `product_id` in that modality's table."""
        ...

    def search(self, modality: Modality, query: Vector, k: int) -> list[Hit]:
        """Top-`k` by cosine similarity, best first; fewer if the table is smaller."""
        ...

    def get(self, modality: Modality, product_id: str) -> Vector | None: ...

    def count(self, modality: Modality) -> int: ...


class InMemoryStore:
    """Exact cosine search over numpy. Test infrastructure, already working."""

    def __init__(self) -> None:
        self._data: dict[Modality, dict[str, Vector]] = {"image": {}, "caption": {}}

    def add(self, modality: Modality, product_id: str, vector: Vector) -> None:
        self._data[modality][product_id] = vector

    def search(self, modality: Modality, query: Vector, k: int) -> list[Hit]:
        rows = self._data[modality]
        if not rows:
            return []
        ids = list(rows)
        sims = np.stack([rows[i] for i in ids]) @ query
        order = np.argsort(-sims, kind="stable")[:k]
        return [Hit(ids[int(i)], float(sims[i])) for i in order]

    def get(self, modality: Modality, product_id: str) -> Vector | None:
        return self._data[modality].get(product_id)

    def count(self, modality: Modality) -> int:
        return len(self._data[modality])


class PgVectorStore:
    """`VectorStore` over PostgreSQL + pgvector with an HNSW index per modality.

    `dsn` comes from the environment in integration tests; never connect in `__init__` of a
    unit-tested path. Batch inserts (`executemany`/COPY) matter for a 10k+ catalogue: expose
    `add_many` if you need it. `search` must use the cosine operator so scores match
    `InMemoryStore` (similarity = 1 - distance).
    """

    def __init__(self, dsn: str, dims: dict[Modality, int]) -> None:
        raise NotImplementedError

    def create_schema(self) -> None:
        """Runs `SCHEMA_SQL` (idempotent)."""
        raise NotImplementedError

    def add(self, modality: Modality, product_id: str, vector: Vector) -> None:
        raise NotImplementedError

    def add_many(self, modality: Modality, items: Sequence[tuple[str, Vector]]) -> None:
        raise NotImplementedError

    def search(self, modality: Modality, query: Vector, k: int) -> list[Hit]:
        raise NotImplementedError

    def get(self, modality: Modality, product_id: str) -> Vector | None:
        raise NotImplementedError

    def count(self, modality: Modality) -> int:
        raise NotImplementedError
