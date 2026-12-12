"""Virtual keys: what applications hold instead of provider keys."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from psycopg import AsyncConnection
from psycopg.rows import TupleRow


class InvalidKey(Exception):
    """Unknown, revoked or expired key: HTTP 401. Never reveal which of the three."""


@dataclass(frozen=True, slots=True)
class KeyLimits:
    max_budget_usd: float
    budget_duration_s: int  # budget resets every period (LiteLLM `budget_duration`)
    rpm_limit: int
    tpm_limit: int


@dataclass(frozen=True, slots=True)
class VirtualKey:
    """Stored record. The secret itself is never stored, only its hash."""

    key_id: str
    team: str
    secret_hash: str
    limits: KeyLimits
    allowed_models: frozenset[str] = field(default_factory=frozenset)  # aliases; empty = none
    revoked: bool = False


@dataclass(frozen=True, slots=True)
class IssuedKey:
    key: VirtualKey
    secret: str  # shown to the caller exactly once, e.g. "sk-gw-..."


class KeyStore(Protocol):
    """Persistence (PostgreSQL in production)."""

    async def put(self, key: VirtualKey) -> None: ...

    async def get_by_hash(self, secret_hash: str) -> VirtualKey | None: ...

    async def revoke(self, key_id: str) -> None: ...


class PostgresKeyStore:
    """`KeyStore` over a `psycopg` async connection (a `virtual_keys` table, unique `secret_hash`).
    Integration-tested only."""

    def __init__(self, conn: AsyncConnection[TupleRow]) -> None:
        self._conn = conn

    async def put(self, key: VirtualKey) -> None:
        raise NotImplementedError

    async def get_by_hash(self, secret_hash: str) -> VirtualKey | None:
        raise NotImplementedError

    async def revoke(self, key_id: str) -> None:
        raise NotImplementedError


class KeyService:
    def __init__(self, store: KeyStore) -> None:
        self._store = store

    async def issue(
        self, team: str, limits: KeyLimits, allowed_models: frozenset[str]
    ) -> IssuedKey:
        """Create a key for `team` with a cryptographically random secret.

        Persist only a hash of the secret (SHA-256 is enough for high-entropy secrets) and
        return the plaintext once. Two calls never return the same secret or key id.
        """
        raise NotImplementedError

    async def authenticate(self, authorization_header: str | None) -> VirtualKey:
        """Resolve `Authorization: Bearer <secret>` to its stored key.

        Raises `InvalidKey` for a missing/malformed header, unknown or revoked key. Compare
        hashes, not secrets, and use a constant-time comparison where you compare secrets.
        """
        raise NotImplementedError
