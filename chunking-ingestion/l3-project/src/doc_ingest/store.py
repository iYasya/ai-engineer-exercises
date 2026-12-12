"""Vector store boundary: an in-memory fake for unit tests and the pgvector implementation."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol

from doc_ingest.models import Chunk, DocumentStatus


@dataclass(frozen=True)
class DocumentRecord:
    document_id: str
    content_hash: str
    status: DocumentStatus
    error: str | None = None


@dataclass(frozen=True)
class SearchHit:
    chunk: Chunk
    score: float  # higher is more similar


class VectorStore(Protocol):
    def get_document(self, document_id: str) -> DocumentRecord | None: ...

    def list_documents(self) -> list[DocumentRecord]:
        """All known documents, including failed ones; excluding deleted ones."""
        ...

    def replace_document(self, record: DocumentRecord, chunks: Sequence[Chunk]) -> None:
        """Atomically (one transaction) swap all chunks of the document for `chunks` and store
        `record`. Idempotent: calling it twice with the same arguments leaves one copy."""
        ...

    def mark_failed(self, document_id: str, content_hash: str, error: str) -> None:
        """Record the failure without touching the document's previously indexed chunks."""
        ...

    def delete_document(self, document_id: str) -> None:
        """Remove the document and all its chunks. Unknown ids are a no-op."""
        ...

    def search(self, query_vector: Sequence[float], k: int) -> list[SearchHit]: ...

    def chunks_of(self, document_id: str) -> list[Chunk]:
        """Chunks in `position` order."""
        ...


class InMemoryStore:
    """Test infrastructure: a dict-backed `VectorStore` with cosine search. Implement it
    first (it is the executable spec of the protocol), then mirror it in `PgVectorStore`."""

    def get_document(self, document_id: str) -> DocumentRecord | None:
        raise NotImplementedError

    def list_documents(self) -> list[DocumentRecord]:
        raise NotImplementedError

    def replace_document(self, record: DocumentRecord, chunks: Sequence[Chunk]) -> None:
        raise NotImplementedError

    def mark_failed(self, document_id: str, content_hash: str, error: str) -> None:
        raise NotImplementedError

    def delete_document(self, document_id: str) -> None:
        raise NotImplementedError

    def search(self, query_vector: Sequence[float], k: int) -> list[SearchHit]:
        raise NotImplementedError

    def chunks_of(self, document_id: str) -> list[Chunk]:
        raise NotImplementedError


class PgVectorStore:
    """`VectorStore` over PostgreSQL + pgvector (psycopg 3, schema in `db/schema.sql`).
    Same contract as `InMemoryStore`; `replace_document` is one transaction; search uses the
    cosine-distance operator with an HNSW index. Covered by `integration` tests only."""

    def __init__(self, dsn: str, dimensions: int) -> None:
        raise NotImplementedError

    def get_document(self, document_id: str) -> DocumentRecord | None:
        raise NotImplementedError

    def list_documents(self) -> list[DocumentRecord]:
        raise NotImplementedError

    def replace_document(self, record: DocumentRecord, chunks: Sequence[Chunk]) -> None:
        raise NotImplementedError

    def mark_failed(self, document_id: str, content_hash: str, error: str) -> None:
        raise NotImplementedError

    def delete_document(self, document_id: str) -> None:
        raise NotImplementedError

    def search(self, query_vector: Sequence[float], k: int) -> list[SearchHit]:
        raise NotImplementedError

    def chunks_of(self, document_id: str) -> list[Chunk]:
        raise NotImplementedError
