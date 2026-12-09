"""Document rules: ownership, upload limits, storage keys. Implement the methods below."""

from __future__ import annotations

import uuid

from document_api.config import Settings
from document_api.models import Document, User
from document_api.repositories.documents import DocumentRepository
from document_api.schemas import DocumentCreate, DocumentUpdate
from document_api.storage import FileStorage


class DocumentService:
    def __init__(
        self, documents: DocumentRepository, storage: FileStorage, settings: Settings
    ) -> None:
        self.documents = documents
        self.storage = storage
        self.settings = settings

    async def upload(
        self, owner: User, meta: DocumentCreate, filename: str, content_type: str, data: bytes
    ) -> Document:
        """Store the bytes under a generated key and the metadata with `status="pending"`.

        `UploadTooLarge` above `settings.max_upload_bytes`.
        """
        raise NotImplementedError

    async def get_owned(self, owner: User, document_id: uuid.UUID) -> Document:
        """`DocumentNotFound` when it does not exist *or* belongs to someone else
        (do not reveal that another user's document exists)."""
        raise NotImplementedError

    async def list_owned(
        self, owner: User, *, limit: int, offset: int
    ) -> tuple[list[Document], int]:
        raise NotImplementedError

    async def update(self, owner: User, document_id: uuid.UUID, data: DocumentUpdate) -> Document:
        raise NotImplementedError

    async def delete(self, owner: User, document_id: uuid.UUID) -> None:
        """Delete the row and the stored file."""
        raise NotImplementedError
