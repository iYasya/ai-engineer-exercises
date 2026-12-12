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
    """Text -> vectors. Production: `OllamaEmbedder` (`nomic-embed-text`); tests use a fake."""

    async def embed(self, texts: list[str]) -> list[list[float]]: ...


class OllamaEmbedder:
    """`Embedder` on a local Ollama server (`Settings.ollama_url`, `Settings.embedding_model`,
    `nomic-embed-text`), called with `httpx2` (`POST /api/embed`). Returns one vector per text, in
    order. Raises `EmbedderUnavailable` when Ollama cannot be reached or the model is not pulled."""

    def __init__(self, base_url: str, model: str) -> None:
        raise NotImplementedError

    async def embed(self, texts: list[str]) -> list[list[float]]:
        raise NotImplementedError


class EmbedderUnavailable(Exception):
    """Ollama is down or the model is missing; the worker retries the job like `LlmUnavailable`."""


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
