"""Permissions-aware retrieval and the stale-permission window."""

from __future__ import annotations

import asyncio
import time
from collections.abc import Awaitable, Callable
from dataclasses import dataclass

from .connector import Connector
from .index import ChunkIndex
from .models import Chunk, UserContext
from .source import SourceClient


class Retriever:
    def __init__(self, index: ChunkIndex, source: SourceClient | None = None) -> None:
        self.index = index
        self.source = source

    async def search(
        self, user: UserContext, query: str, k: int = 5, *, verify_with_source: bool = False
    ) -> list[Chunk]:
        """Search with `user.principals`. With `verify_with_source`, every returned chunk's
        document is re-checked via `source.can_open(user.user_id, doc_id)` and dropped when
        refused (closes the stale window at the cost of latency). Raises `ValueError` if
        verification is requested without a source."""
        raise NotImplementedError


@dataclass(frozen=True)
class StaleWindow:
    """How long a revoked document kept appearing. `seconds` is measured by `clock`; `revoked_at`
    and `gone_at` are the `clock` readings right after `revoke()` and when the chunk disappeared
    (the `revoked at | gone at | window s` columns of the README table)."""

    seconds: float
    syncs_needed: int
    revoked_at: float
    gone_at: float


async def measure_stale_window(
    retriever: Retriever,
    connector: Connector,
    user: UserContext,
    query: str,
    doc_id: str,
    *,
    revoke: Callable[[], None],
    clock: Callable[[], float] = time.monotonic,
    sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
    sync_interval_s: float = 0.0,
    max_syncs: int = 10,
    refresh_principals: Callable[[UserContext], Awaitable[UserContext]] | None = None,
) -> StaleWindow:
    """Call `revoke()` (revokes the user's access in the source), then run sync cycles
    (waiting `sync_interval_s` between them through `sleep`, so tests pair a fake sleep with
    a fake `clock`) until `retriever.search` no longer returns a chunk
    of `doc_id`. Raises `TimeoutError` after `max_syncs` cycles.

    A group-membership revoke changes no document, so the chunk ACLs stay the same and only
    the user's principals change: pass `refresh_principals` (e.g. a wrapper around
    `acl.expand_user_principals` with your group list) and it is applied to `user` after each
    sync cycle. Without it the same `user` is searched every cycle (document-ACL revokes)."""
    raise NotImplementedError
