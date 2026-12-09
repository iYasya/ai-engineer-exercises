"""Sign-up and login rules. Implement the methods below."""

from __future__ import annotations

from document_api.config import Settings
from document_api.models import User
from document_api.repositories.users import UserRepository
from document_api.schemas import Token, UserCreate


class AuthService:
    def __init__(self, users: UserRepository, settings: Settings) -> None:
        self.users = users
        self.settings = settings

    async def register(self, data: UserCreate) -> User:
        """Hash the password and store the user; `EmailAlreadyRegistered` on a duplicate email."""
        raise NotImplementedError

    async def login(self, email: str, password: str) -> Token:
        """`NotAuthenticated` for an unknown email and a wrong password alike.

        The same error for both cases prevents user enumeration.
        """
        raise NotImplementedError
