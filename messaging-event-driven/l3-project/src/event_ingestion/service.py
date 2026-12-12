"""The API module: stores a document and its event, never calls processing directly."""

from __future__ import annotations

from event_ingestion.models import Document, DocumentRepository


class IngestionService:
    def __init__(self, repo: DocumentRepository) -> None:
        self.repo = repo

    async def upload_document(
        self, filename: str, content: bytes, *, trace_id: str | None = None
    ) -> Document:
        """Create a document id and a `document.uploaded` event (new event id, the given trace id
        or a fresh one) and save both with `save_with_outbox`. Does not touch the broker: an
        unavailable SNS must not fail the upload. `ValueError` for empty content."""
        raise NotImplementedError
