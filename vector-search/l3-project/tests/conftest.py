"""Fixtures. `store` is an exact `InMemoryVectorStore` seeded with three tenants (one small) and
two document types, so unit tests need no database. Tests marked `integration` need PostgreSQL
with pgvector (`VECTOR_SEARCH_DSN`) and are deselected by default."""

from __future__ import annotations

import os
from uuid import uuid4

import numpy as np
import pytest

from vector_search.fakes import InMemoryVectorStore
from vector_search.models import Chunk

TEST_DIM = 8
"""Unit tests use small vectors; the benchmark and the migration use `EMBEDDING_DIM` (1536)."""


def make_chunks(tenant_id: str, doc_type: str, n: int, rng: np.random.Generator) -> list[Chunk]:
    vectors = rng.normal(size=(n, TEST_DIM))
    return [
        Chunk(uuid4(), tenant_id, doc_type, f"{tenant_id}/{doc_type}/{i}", tuple(map(float, v)))
        for i, v in enumerate(vectors)
    ]


@pytest.fixture
def rng() -> np.random.Generator:
    return np.random.default_rng(0)


@pytest.fixture
def store(rng: np.random.Generator) -> InMemoryVectorStore:
    s = InMemoryVectorStore(dim=TEST_DIM)
    s.add(make_chunks("acme", "faq", 30, rng))
    s.add(make_chunks("acme", "manual", 5, rng))
    s.add(make_chunks("globex", "faq", 30, rng))
    s.add(make_chunks("tiny", "faq", 12, rng))  # the small tenant (the 1% tenant of the dataset)
    return s


@pytest.fixture
def query_vector(rng: np.random.Generator) -> list[float]:
    return [float(x) for x in rng.normal(size=TEST_DIM)]


@pytest.fixture
def dsn() -> str:
    value = os.environ.get("VECTOR_SEARCH_DSN")
    if not value:
        pytest.skip("VECTOR_SEARCH_DSN is not set")
    return value
