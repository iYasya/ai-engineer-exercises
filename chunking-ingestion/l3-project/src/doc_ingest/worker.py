"""The ingestion worker: runs a `SyncPlan` with retries and per-document isolation."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from doc_ingest.chunking import Chunker
from doc_ingest.embeddings import Embedder
from doc_ingest.models import DocumentOutcome, IngestReport, SourceDocument
from doc_ingest.store import VectorStore


@dataclass(frozen=True)
class RetryPolicy:
    max_attempts: int = 3
    base_delay_s: float = 0.5  # exponential backoff: base * 2 ** (attempt - 1)


class IngestWorker:
    def __init__(
        self,
        store: VectorStore,
        embedder: Embedder,
        chunker: Chunker,
        retry: RetryPolicy = RetryPolicy(),
        sleep: Callable[[float], None] = lambda _s: None,
    ) -> None:
        raise NotImplementedError

    def sync(self, root: Path, base_url: str) -> IngestReport:
        """Discover -> plan -> process every `to_index` document -> delete `to_delete`.

        Unchanged documents are never loaded, chunked or embedded. A document that still fails
        after `max_attempts` (loader error, embedding error) is stored as `failed` with the
        error message, its old chunks stay searchable, and the run continues with the next
        document. A second `sync` on the same inputs changes nothing and makes no embedding call.
        """
        raise NotImplementedError

    def process_document(self, source: SourceDocument) -> DocumentOutcome:
        """Load, chunk, embed and `replace_document` for one document (the stored record gets
        `source.content_hash`, the chunks `source.source_url`), retrying only transient
        errors (`EmbeddingError`); `LoaderError` fails immediately. The sleep between attempts
        uses the injected `sleep`."""
        raise NotImplementedError

    def reindex_all(self) -> IngestReport:
        """Re-embed every document whose chunks have another `embedding_model` than the
        current embedder (model change), leaving documents already on the new model alone."""
        raise NotImplementedError
