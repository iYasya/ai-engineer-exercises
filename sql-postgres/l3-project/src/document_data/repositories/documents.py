"""Data access for documents. Implement the methods below."""

from __future__ import annotations

import uuid
from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession

from document_data.models import Document


class DocumentNotFoundError(Exception):
    """Raised when a document id does not exist."""


class DocumentRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get(self, document_id: uuid.UUID) -> Document | None:
        raise NotImplementedError

    async def add(self, document: Document) -> Document:
        """Insert and flush, so server defaults (`created_at`, `updated_at`) are loaded."""
        raise NotImplementedError

    async def delete(self, document: Document) -> None:
        raise NotImplementedError

    async def list_for_owner(
        self, owner_id: uuid.UUID, *, limit: int, offset: int
    ) -> tuple[list[Document], int]:
        """A page of the owner's documents, newest first, and the owner's total count."""
        raise NotImplementedError

    async def search_by_metadata(
        self, owner_id: uuid.UUID, fragment: dict[str, Any]
    ) -> list[Document]:
        """The owner's documents whose `metadata` contains `fragment` (JSONB `@>`)."""
        raise NotImplementedError

    async def latest_per_user(self) -> list[Document]:
        """Each user's most recent document (CTE + `row_number()`)."""
        raise NotImplementedError

    async def list_with_owners(self, *, limit: int) -> list[Document]:
        """Documents with `owner` loaded using `selectinload`: two queries total, no N+1."""
        raise NotImplementedError

    async def mark_processed(self, document_id: uuid.UUID, word_count: int) -> Document:
        """Set `status="processed"` and `word_count` in one transaction.

        Lock the row with `SELECT ... FOR UPDATE` first, so two concurrent updates serialize and
        neither is lost. Raise `DocumentNotFoundError` if the id does not exist.
        """
        raise NotImplementedError
