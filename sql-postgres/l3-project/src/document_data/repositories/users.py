"""Data access for users. Implement the methods below."""

from __future__ import annotations

import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from document_data.models import User
from document_data.queries import UserDocumentCount


class EmailTakenError(Exception):
    """Raised by `add` when the email is already registered (unique violation)."""


class UserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get(self, user_id: uuid.UUID) -> User | None:
        raise NotImplementedError

    async def get_by_email(self, email: str) -> User | None:
        raise NotImplementedError

    async def add(self, user: User) -> User:
        """Insert and flush. Raise `EmailTakenError` on a duplicate email; the session stays
        usable afterwards (use a SAVEPOINT, `begin_nested`, so the outer transaction survives).
        """
        raise NotImplementedError

    async def document_counts(self, *, min_documents: int = 0) -> list[UserDocumentCount]:
        """The "documents per user" report, including users with zero documents."""
        raise NotImplementedError
