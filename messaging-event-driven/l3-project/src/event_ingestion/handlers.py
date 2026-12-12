"""The three business handlers. Each one is a `Handler` and must be safe to run twice."""

from __future__ import annotations

from typing import Literal, Protocol

from anthropic import AsyncAnthropic

from event_ingestion.events import DocumentEvent

# Model ids are configuration, not inline in calls. Summaries are a bulk role (every document),
# so they run on Haiku 5.5; embeddings run locally on Ollama.
SUMMARY_MODEL = "claude-haiku-5-5"
SUMMARY_MAX_TOKENS = 16000  # adaptive thinking counts toward max_tokens, so leave room
SUMMARY_EFFORT: Literal["low", "medium", "high", "xhigh", "max"] = "low"
EMBEDDING_MODEL = "nomic-embed-text"


class Embedder(Protocol):
    async def embed(self, text: str) -> list[float]: ...


class OllamaEmbedder:
    """`Embedder` on a local Ollama server (`nomic-embed-text` by default), called with `httpx2`
    (`POST {base_url}/api/embed`). Raises `RateLimited` never; an unreachable server or a model
    that was not pulled raises an ordinary exception, so the message is retried and then
    dead-lettered."""

    def __init__(
        self, base_url: str = "http://localhost:11434", model: str = EMBEDDING_MODEL
    ) -> None:
        self.base_url = base_url
        self.model = model

    async def embed(self, text: str) -> list[float]:
        raise NotImplementedError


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
    """`document.parsed`: summarize with the Messages API (`SUMMARY_MODEL`, Haiku 5.5: a bulk role).
    Haiku 5.5 thinks adaptively and rejects non-default sampling parameters: send no
    `temperature`, send `max_tokens=self.max_tokens` and `output_config={"effort": self.effort}`.
    A `RateLimitError` from the SDK becomes `consumer.RateLimited` with the `retry-after` header
    value; the SDK's own retries should be low so the queue does the waiting."""

    def __init__(
        self,
        store: ProcessingStore,
        client: AsyncAnthropic,
        model: str = SUMMARY_MODEL,
        *,
        max_tokens: int = SUMMARY_MAX_TOKENS,
        effort: Literal["low", "medium", "high", "xhigh", "max"] = SUMMARY_EFFORT,
    ) -> None:
        self.store = store
        self.client = client
        self.model = model
        self.max_tokens = max_tokens
        self.effort = effort

    async def __call__(self, event: DocumentEvent) -> None:
        raise NotImplementedError
