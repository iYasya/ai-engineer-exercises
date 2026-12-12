"""Incremental connector: documents + ACLs from the source into the chunk index."""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable
from typing import Protocol

from .index import ChunkIndex
from .models import SyncReport
from .source import SourceClient


class CheckpointStore(Protocol):
    def load(self) -> str | None:
        """The saved delta token, or None before the first sync."""
        ...

    def save(self, delta_token: str) -> None:
        """Persist the token. Called only after the whole run was applied to the index."""
        ...


class InMemoryCheckpointStore:
    """Stand-in for a file/DB store. Tests make a 'restart' by reusing the same instance
    with a new `Connector`. Already working."""

    def __init__(self) -> None:
        self._token: str | None = None

    def load(self) -> str | None:
        return self._token

    def save(self, delta_token: str) -> None:
        self._token = delta_token


class Connector:
    def __init__(
        self,
        source: SourceClient,
        index: ChunkIndex,
        checkpoint: CheckpointStore,
        *,
        sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
        max_retries: int = 5,
    ) -> None:
        self.source = source
        self.index = index
        self.checkpoint = checkpoint
        self.sleep = sleep
        self.max_retries = max_retries

    async def sync(self) -> SyncReport:
        """Run one sync: resume from the saved delta token (or full sync), follow `next_page`
        until a `delta_token` arrives, upsert changed documents (re-chunked, with their ACL
        replaced, not merged), delete removed ones, then save the new token.
        On `RateLimitedError` wait `retry_after_s` through `self.sleep` (when it is `None`, as with
        Drive's 403 `rateLimitExceeded`, use exponential backoff: 1 s, 2 s, 4 s, ...) and retry the
        same page, at most `max_retries` times in a row, then re-raise. The token is not saved if
        the run fails midway, so the next run repeats it (upserts must be idempotent)."""
        raise NotImplementedError
