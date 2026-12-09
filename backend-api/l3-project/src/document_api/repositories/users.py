"""Data access for users: SQL only, no business rules. Implement the methods below."""

from __future__ import annotations

import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from document_api.models import User


class UserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get(self, user_id: uuid.UUID) -> User | None:
        raise NotImplementedError

    async def get_by_email(self, email: str) -> User | None:
        raise NotImplementedError

    async def add(self, user: User) -> User:
        raise NotImplementedError
