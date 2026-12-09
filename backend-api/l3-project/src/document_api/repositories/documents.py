"""Data access for documents: SQL only, no business rules. Implement the methods below."""

from __future__ import annotations

import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from document_api.models import Document


class DocumentRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get(self, document_id: uuid.UUID) -> Document | None:
        raise NotImplementedError

    async def list_for_owner(
        self, owner_id: uuid.UUID, *, limit: int, offset: int
    ) -> tuple[list[Document], int]:
        """A page of the owner's documents, newest first, and the owner's total count."""
        raise NotImplementedError

    async def add(self, document: Document) -> Document:
        raise NotImplementedError

    async def delete(self, document: Document) -> None:
        raise NotImplementedError
