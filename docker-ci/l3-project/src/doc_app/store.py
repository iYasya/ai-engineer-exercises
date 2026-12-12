"""Document and vector storage (PostgreSQL + pgvector) behind a port, plus the embedder port."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Chunk:
    document_id: str
    index: int
    text: str
    embedding: list[float]


class Embedder(Protocol):
    """Text -> vectors (the embedding model is your choice; tests use a fake)."""

    async def embed(self, texts: list[str]) -> list[list[float]]: ...


class DocumentStore(Protocol):
    async def save_document(self, document_id: str, filename: str, content: bytes) -> None:
        """Store the uploaded bytes (API side, before the job is enqueued)."""
        ...

    async def load_document(self, document_id: str) -> bytes:
        """The stored bytes. `KeyError` for an unknown id."""
        ...

    async def replace_index(self, document_id: str, summary: str, chunks: list[Chunk]) -> None:
        """Delete the document's previous chunks and summary and write these, in ONE transaction,
        so re-running a job never duplicates rows."""
        ...


class InMemoryDocumentStore:
    """Test double, already working: dict-backed `DocumentStore`."""

    def __init__(self) -> None:
        self.documents: dict[str, tuple[str, bytes]] = {}
        self.summaries: dict[str, str] = {}
        self.chunks: dict[str, list[Chunk]] = {}

    async def save_document(self, document_id: str, filename: str, content: bytes) -> None:
        self.documents[document_id] = (filename, content)

    async def load_document(self, document_id: str) -> bytes:
        return self.documents[document_id][1]

    async def replace_index(self, document_id: str, summary: str, chunks: list[Chunk]) -> None:
        self.summaries[document_id] = summary
        self.chunks[document_id] = list(chunks)


class PgDocumentStore:
    """`DocumentStore` on PostgreSQL with a pgvector `vector` column (`asyncpg` pool). The schema
    (tables, `CREATE EXTENSION vector`, an HNSW index) is yours."""

    def __init__(self, database_url: str) -> None:
        raise NotImplementedError

    async def save_document(self, document_id: str, filename: str, content: bytes) -> None:
        raise NotImplementedError

    async def load_document(self, document_id: str) -> bytes:
        raise NotImplementedError

    async def replace_index(self, document_id: str, summary: str, chunks: list[Chunk]) -> None:
        raise NotImplementedError
