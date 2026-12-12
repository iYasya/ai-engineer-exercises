"""Fixtures use the in-memory fakes only. Tests never touch Neo4j or a real model."""

from __future__ import annotations

import pytest

from graphrag_lab.fakes import HashEmbedder, InMemoryGraphStore, InMemoryVectorStore
from graphrag_lab.models import Document, GraphSchema


@pytest.fixture
def schema() -> GraphSchema:
    return GraphSchema(
        entity_types=frozenset({"Person", "Company", "Project"}),
        relation_types=frozenset({"WORKS_AT", "FOUNDED", "OWNS", "ACQUIRED"}),
    )


@pytest.fixture
def graph() -> InMemoryGraphStore:
    return InMemoryGraphStore()


@pytest.fixture
def vectors() -> InMemoryVectorStore:
    return InMemoryVectorStore()


@pytest.fixture
def embedder() -> HashEmbedder:
    return HashEmbedder()


@pytest.fixture
def docs() -> list[Document]:
    return [
        Document("d1", "Sam Altman is the CEO of OpenAI Inc. OpenAI works on GPT."),
        Document("d2", "Open AI was backed by Microsoft. Microsoft acquired no one that year."),
        Document("d3", "Anna founded Acme Ltd. Acme owns Project Atlas."),
    ]
