"""The enterprise source (Google Drive or Confluence-like): protocol, errors and a working fake."""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from typing import Protocol

import httpx2

from .models import DeltaPage, Document


class RateLimitedError(Exception):
    """The source throttled us: HTTP 429, or Google Drive's usual 403 `rateLimitExceeded`.
    `retry_after_s` is the `Retry-After` header value, or `None` when the source sent none (Drive
    often does not): the caller then picks its own exponential backoff."""

    def __init__(self, retry_after_s: float | None = None) -> None:
        super().__init__(f"rate limited, retry after {retry_after_s}s")
        self.retry_after_s = retry_after_s


class SourceClient(Protocol):
    async def delta(self, page_or_token: str | None) -> DeltaPage:
        """`None` = full initial sync; a `next_page` value continues a run; a saved
        `delta_token` returns only changes since. May raise `RateLimitedError`."""
        ...

    async def group_members(self, group_id: str) -> tuple[frozenset[str], frozenset[str]]:
        """(direct user ids, direct child group ids) of a group."""
        ...

    async def can_open(self, user_id: str, doc_id: str) -> bool:
        """Live permission check against the source (used for top-k verification)."""
        ...


class DriveSourceClient:
    """Real `SourceClient` for Google Drive (Changes API); Confluence Cloud Free is the
    alternative (no change token there: poll CQL `lastmodified` and keep your own watermark).

    Every call runs with a delegated or service token from `token_provider`; the scopes and why
    they are needed go in the security checklist. Used only by `live` tests."""

    def __init__(
        self, http: httpx2.AsyncClient, token_provider: Callable[[], Awaitable[str]]
    ) -> None:
        self.http = http
        self.token_provider = token_provider

    async def delta(self, page_or_token: str | None) -> DeltaPage:
        """`None` = full initial sync: take `changes.getStartPageToken` first, then list the files
        (`files.list`, all pages) and return `next_page` until done, with that start token as
        `delta_token`. A saved `delta_token` (`startPageToken`) calls `changes.list`: map changed
        files to `Document` (`permissions.list` resolved to user and group ids), `nextPageToken`
        to `next_page`, `newStartPageToken` to `delta_token`, and removed or trashed files to
        `deleted_ids`. HTTP 429 (or 403 `rateLimitExceeded`) raises
        `RateLimitedError(retry_after_s)`: the `Retry-After` value if the header is present,
        `None` if it is absent (Drive often sends none)."""
        raise NotImplementedError

    async def group_members(self, group_id: str) -> tuple[frozenset[str], frozenset[str]]:
        """Members of a group (Cloud Identity Groups API, all pages): split users and nested
        groups."""
        raise NotImplementedError

    async def can_open(self, user_id: str, doc_id: str) -> bool:
        """Live check of the file's permissions for `user_id` (403/404 means False)."""
        raise NotImplementedError


class FakeSource:
    """In-memory source with delta tokens, paging, nested groups and `throttle_next(n)`.
    Working test infrastructure; documents/groups are mutated directly by tests.
    Token `t:<N>` means "state after document revision N"; `put` and `delete` bump the revision,
    `set_group` does not (a membership change is not a document change)."""

    def __init__(self, page_size: int = 2) -> None:
        self.page_size = page_size
        self.docs: dict[str, Document] = {}
        self.groups: dict[str, tuple[set[str], set[str]]] = {}
        self.delta_calls = 0
        self._revision = 0
        self._doc_rev: dict[str, int] = {}
        self._deleted_rev: dict[str, int] = {}
        self._throttle = 0
        self._retry_after_s: float | None = 0.01

    def throttle_next(self, n: int, retry_after_s: float | None = 0.01) -> None:
        """Raise `RateLimitedError(retry_after_s)` for `n` delta calls (`None`: no header)."""
        self._throttle = n
        self._retry_after_s = retry_after_s

    def put(self, doc: Document) -> None:
        self._revision += 1
        self.docs[doc.doc_id] = doc
        self._doc_rev[doc.doc_id] = self._revision
        self._deleted_rev.pop(doc.doc_id, None)

    def delete(self, doc_id: str) -> None:
        self._revision += 1
        del self.docs[doc_id]
        self._doc_rev.pop(doc_id, None)
        self._deleted_rev[doc_id] = self._revision

    def set_group(self, group_id: str, users: set[str], child_groups: set[str]) -> None:
        self.groups[group_id] = (users, child_groups)

    async def delta(self, page_or_token: str | None) -> DeltaPage:
        self.delta_calls += 1
        if self._throttle > 0:
            self._throttle -= 1
            raise RateLimitedError(self._retry_after_s)
        since, offset = 0, 0
        if page_or_token is not None:
            kind, _, rest = page_or_token.partition(":")
            if kind == "t":
                since = int(rest)
            else:  # "p:<since>:<offset>"
                s, _, o = rest.partition(":")
                since, offset = int(s), int(o)
        changed = sorted(i for i, r in self._doc_rev.items() if r > since)
        deleted = sorted(i for i, r in self._deleted_rev.items() if r > since and since > 0)
        page = changed[offset : offset + self.page_size]
        docs = [self.docs[i] for i in page]
        if offset + self.page_size < len(changed):
            return DeltaPage(changed=docs, next_page=f"p:{since}:{offset + self.page_size}")
        return DeltaPage(changed=docs, deleted_ids=deleted, delta_token=f"t:{self._revision}")

    async def group_members(self, group_id: str) -> tuple[frozenset[str], frozenset[str]]:
        users, children = self.groups.get(group_id, (set(), set()))
        return frozenset(users), frozenset(children)

    async def can_open(self, user_id: str, doc_id: str) -> bool:
        doc = self.docs.get(doc_id)
        if doc is None:
            return False
        principals = {user_id} | {
            g for g in self.groups if await self._member_of(user_id, g, set())
        }
        return bool(principals & doc.allowed_principals)

    async def _member_of(self, user_id: str, group_id: str, seen: set[str]) -> bool:
        if group_id in seen:
            return False
        seen.add(group_id)
        users, children = self.groups.get(group_id, (set(), set()))
        if user_id in users:
            return True
        return any([await self._member_of(user_id, c, seen) for c in children])
