"""Fixtures: a seeded in-memory store, a fake LLM and an ASGI client. No network, no real LLM."""

from __future__ import annotations

from collections.abc import AsyncIterator
from datetime import UTC, datetime, timedelta

import httpx2
import pytest

from doc_service.llm import FakeLlm
from doc_service.models import Chunk, Conversation, Document
from doc_service.rest.app import create_app
from doc_service.store import InMemoryStore


@pytest.fixture
def store() -> InMemoryStore:
    """30 documents, each with 2 chunks and 1 conversation; `created_at` one minute apart."""
    store = InMemoryStore()
    start = datetime(2026, 1, 1, tzinfo=UTC)
    for i in range(30):
        doc = Document(
            id=f"doc-{i:02d}",
            title=f"Document {i:02d}",
            text=f"Text {i}",
            created_at=start + timedelta(minutes=i),
        )
        store.add_document(doc)
        for j in range(2):
            store.add_chunk(Chunk(id=f"{doc.id}-c{j}", document_id=doc.id, text=f"chunk {j}"))
        store.add_conversation(Conversation(id=f"{doc.id}-conv", document_id=doc.id))
    return store


@pytest.fixture
def llm() -> FakeLlm:
    return FakeLlm()


@pytest.fixture
async def client(store: InMemoryStore, llm: FakeLlm) -> AsyncIterator[httpx2.AsyncClient]:
    transport = httpx2.ASGITransport(app=create_app(store, llm))
    async with httpx2.AsyncClient(transport=transport, base_url="http://test") as client:
        yield client
