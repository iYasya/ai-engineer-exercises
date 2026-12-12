"""Shared data models."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True)
class UserContext:
    """The signed-in user. `principals` = the user id plus every group id (nested groups
    expanded) the user belongs to; it is what chunk ACLs are matched against."""

    user_id: str
    access_token: str
    principals: frozenset[str] = frozenset()


@dataclass(frozen=True)
class Document:
    """A document as the source returns it. `allowed_principals` is the ACL after resolving
    permissions to user and group ids (groups are NOT yet expanded)."""

    doc_id: str
    title: str
    text: str
    allowed_principals: frozenset[str]
    modified_at: datetime


@dataclass(frozen=True)
class Chunk:
    """An indexed piece of a document. Carries the allowed principals of its document."""

    chunk_id: str
    doc_id: str
    text: str
    allowed_principals: frozenset[str]


@dataclass(frozen=True)
class DeltaPage:
    """One page of a delta query. `deleted_ids` are documents removed (or no longer visible)
    in the source. Exactly one of `next_page`/`delta_token` is set: `next_page` while more
    pages follow, `delta_token` on the last page (save it to resume later)."""

    changed: list[Document] = field(default_factory=list)
    deleted_ids: list[str] = field(default_factory=list)
    next_page: str | None = None
    delta_token: str | None = None


@dataclass(frozen=True)
class SyncReport:
    """What one `Connector.sync` run did."""

    upserted: int
    deleted: int
    throttled_waits: int
    delta_token: str
