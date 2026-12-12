"""`Idempotency-Key` for `POST /generations`."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class StoredResponse:
    request_hash: str
    status_code: int
    headers: dict[str, str]
    body: bytes


@dataclass(slots=True)
class IdempotencyStore:
    """In-memory key -> `StoredResponse`. A real service: Redis with a TTL."""

    entries: dict[str, StoredResponse] = field(default_factory=dict)


def request_hash(method: str, path: str, body: bytes) -> str:
    """Stable hash of what makes two requests 'the same' (canonical JSON body)."""
    raise NotImplementedError


def replay_or_none(store: IdempotencyStore, key: str, request_digest: str) -> StoredResponse | None:
    """Return the stored response for a retry, None for a new key. The same key with a different
    digest raises `InvalidArgumentError` (-> 422). Decide and document what happens when the first
    request is still in flight."""
    raise NotImplementedError
