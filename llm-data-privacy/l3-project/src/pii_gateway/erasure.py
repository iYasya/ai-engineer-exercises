"""Right to erasure across all stores, behind an HTTP endpoint."""

from __future__ import annotations

from fastapi import FastAPI

from pii_gateway.models import ErasureReport
from pii_gateway.stores import (
    AuditLog,
    ConversationStore,
    ProviderStorage,
    ResponseCache,
    VectorIndex,
)


class ErasureService:
    def __init__(
        self,
        conversations: ConversationStore,
        vectors: VectorIndex,
        cache: ResponseCache,
        provider_storage: ProviderStorage,
        audit: AuditLog,
    ) -> None:
        self._conversations = conversations
        self._vectors = vectors
        self._cache = cache
        self._provider_storage = provider_storage
        self._audit = audit

    async def erase(self, user_id: str) -> ErasureReport:
        """Remove the user's data from PostgreSQL, the vector index, the cache and provider
        storage, then append one audit entry with per-store counts and an opaque `user_ref`
        (hash), never the user id or any content.

        If one store fails, still attempt the others, then raise an error that lists the failed
        stores (no partial success is reported) and write NO "erased" audit entry; a retry must
        be safe (idempotent).
        """
        raise NotImplementedError


def create_app(service: ErasureService, *, admin_token: str) -> FastAPI:
    """`DELETE /users/{user_id}/data` -> 200 with the `ErasureReport` as JSON (counts only);
    5xx when any store failed. Requires `Authorization: Bearer <admin_token>` (compare in
    constant time); a missing or wrong token -> 401 and no store is touched. An empty
    `admin_token` raises `ValueError` (never an open endpoint). Swap in your real auth later."""
    raise NotImplementedError
