"""The three business handlers. Each one is a `Handler` and must be safe to run twice."""

from __future__ import annotations

from typing import Protocol

from anthropic import AsyncAnthropic

from event_ingestion.events import DocumentEvent


class Embedder(Protocol):
    async def embed(self, text: str) -> list[float]: ...


class ProcessingStore(Protocol):
    """What the handlers read and write (PostgreSQL in production, a dict-backed fake in tests).
    Every write replaces, so running a handler twice leaves the same state."""

    async def load_content(self, document_id: str) -> bytes:
        """The uploaded bytes. `KeyError` for an unknown id."""
        ...

    async def save_parsed_with_outbox(
        self, document_id: str, text: str, event: DocumentEvent
    ) -> None:
        """Store the parsed text and the outbox row of `event` (`document.parsed`) in ONE
        transaction, like `DocumentRepository.save_with_outbox`."""
        ...

    async def load_text(self, document_id: str) -> str:
        """The parsed text. `KeyError` if the document was not parsed yet."""
        ...

    async def replace_embeddings(self, document_id: str, vectors: list[list[float]]) -> None: ...

    async def save_summary(self, document_id: str, summary: str) -> None: ...


class ParseHandler:
    """`document.uploaded`: extract text, store it, and record a `document.parsed` event (new
    event id, same trace id and document id) through the outbox, not by publishing directly."""

    def __init__(self, store: ProcessingStore) -> None:
        self.store = store

    async def __call__(self, event: DocumentEvent) -> None:
        raise NotImplementedError


class EmbedHandler:
    """`document.parsed`: chunk the text and store the embeddings (`replace_embeddings`)."""

    def __init__(self, store: ProcessingStore, embedder: Embedder) -> None:
        self.store = store
        self.embedder = embedder

    async def __call__(self, event: DocumentEvent) -> None:
        raise NotImplementedError


class SummarizeHandler:
    """`document.parsed`: summarize with the Messages API (default model `claude-opus-5-5`).
    A `RateLimitError` from the SDK becomes `consumer.RateLimited` with the `retry-after` header
    value; the SDK's own retries should be low so the queue does the waiting."""

    def __init__(
        self, store: ProcessingStore, client: AsyncAnthropic, model: str = "claude-opus-5-5"
    ) -> None:
        self.store = store
        self.client = client
        self.model = model

    async def __call__(self, event: DocumentEvent) -> None:
        raise NotImplementedError
