"""Password hashing (pwdlib) and JWT access tokens (pyjwt). Implement the functions below."""

from __future__ import annotations

import uuid

from document_api.config import Settings


def hash_password(password: str) -> str:
    raise NotImplementedError


def verify_password(password: str, password_hash: str) -> bool:
    raise NotImplementedError


def create_access_token(user_id: uuid.UUID, settings: Settings) -> str:
    """JWT with `sub` = user id and `exp` = now + `settings.access_token_minutes`."""
    raise NotImplementedError


def decode_access_token(token: str, settings: Settings) -> uuid.UUID:
    """Return the user id; raise `NotAuthenticated` on a bad signature, expiry or shape."""
    raise NotImplementedError
