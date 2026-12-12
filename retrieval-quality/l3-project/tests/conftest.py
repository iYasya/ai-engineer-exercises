"""Working fixtures on deterministic fakes: a two-tenant corpus, an embedder, stores and models."""

from __future__ import annotations

import pytest

from retrieval_lab.fakes import (
    HashEmbedder,
    InMemoryChunkStore,
    OverlapReranker,
    ScriptedTextModel,
)
from retrieval_lab.models import Chunk, Filters

CORPUS = [
    Chunk(
        chunk_id="a1",
        doc_id="d1",
        tenant_id="acme",
        category="errors",
        text="Error ERR_CONN_4012 means the connection to the gateway timed out",
    ),
    Chunk(
        chunk_id="a2",
        doc_id="d2",
        tenant_id="acme",
        category="billing",
        text="Invoices are issued on the first day of each month",
    ),
    Chunk(
        chunk_id="a3",
        doc_id="d3",
        tenant_id="acme",
        category="billing",
        text="Refunds take five business days to reach your card",
    ),
    Chunk(
        chunk_id="b1",
        doc_id="d4",
        tenant_id="globex",
        category="errors",
        text="Error ERR_CONN_4012 is a Globex secret internal code",
    ),
    Chunk(
        chunk_id="b2",
        doc_id="d5",
        tenant_id="globex",
        category="billing",
        text="Globex invoices are issued weekly",
    ),
]


@pytest.fixture
def embedder() -> HashEmbedder:
    return HashEmbedder()


@pytest.fixture
async def store(embedder: HashEmbedder) -> InMemoryChunkStore:
    return await InMemoryChunkStore.build(CORPUS, embedder)


@pytest.fixture
def reranker() -> OverlapReranker:
    return OverlapReranker()


@pytest.fixture
def acme() -> Filters:
    return Filters(tenant_id="acme")


@pytest.fixture
def text_model() -> ScriptedTextModel:
    return ScriptedTextModel([])
