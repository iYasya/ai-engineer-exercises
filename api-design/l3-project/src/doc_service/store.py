"""Storage port and an in-memory fake. Nothing here talks to a database."""

from __future__ import annotations

from typing import Protocol

from doc_service.models import Chunk, Conversation, Document, Job, NotFoundError


class Store(Protocol):
    def add_document(self, document: Document) -> None: ...
    def get_document(self, document_id: str) -> Document:
        """Raise `NotFoundError` for an unknown id."""
        ...

    def save_document(self, document: Document) -> None: ...
    def delete_document(self, document_id: str) -> None: ...
    def all_documents(self) -> list[Document]:
        """Every document in insertion order. Pagination: `rest/pagination.py`."""
        ...

    def chunks_for(self, document_id: str) -> list[Chunk]: ...
    def conversations_for(self, document_id: str) -> list[Conversation]: ...
    def save_job(self, job: Job) -> None: ...
    def get_job(self, job_id: str) -> Job: ...


class InMemoryStore:
    """Working fake. `query_count` counts `chunks_for` / `conversations_for` calls, so a test can
    show the GraphQL N+1 and its DataLoader fix without a database."""

    def __init__(self) -> None:
        self._documents: dict[str, Document] = {}
        self._chunks: list[Chunk] = []
        self._conversations: list[Conversation] = []
        self._jobs: dict[str, Job] = {}
        self.query_count = 0

    def add_document(self, document: Document) -> None:
        self._documents[document.id] = document

    def get_document(self, document_id: str) -> Document:
        try:
            return self._documents[document_id]
        except KeyError:
            raise NotFoundError(document_id) from None

    def save_document(self, document: Document) -> None:
        self._documents[document.id] = document

    def delete_document(self, document_id: str) -> None:
        self.get_document(document_id)
        del self._documents[document_id]

    def all_documents(self) -> list[Document]:
        return list(self._documents.values())

    def add_chunk(self, chunk: Chunk) -> None:
        self._chunks.append(chunk)

    def add_conversation(self, conversation: Conversation) -> None:
        self._conversations.append(conversation)

    def chunks_for(self, document_id: str) -> list[Chunk]:
        self.query_count += 1
        return [c for c in self._chunks if c.document_id == document_id]

    def conversations_for(self, document_id: str) -> list[Conversation]:
        self.query_count += 1
        return [c for c in self._conversations if c.document_id == document_id]

    def save_job(self, job: Job) -> None:
        self._jobs[job.id] = job

    def get_job(self, job_id: str) -> Job:
        try:
            return self._jobs[job_id]
        except KeyError:
            raise NotFoundError(job_id) from None
