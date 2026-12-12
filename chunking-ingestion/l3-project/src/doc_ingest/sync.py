"""Incremental sync: decide what to (re)index and what to delete, by content hash."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from doc_ingest.models import SourceDocument
from doc_ingest.store import DocumentRecord


@dataclass(frozen=True)
class SyncPlan:
    to_index: tuple[SourceDocument, ...]  # new, changed, or previously failed
    unchanged: tuple[str, ...]  # document ids
    to_delete: tuple[str, ...]  # document ids present in the store but gone from the source


def content_hash(data: bytes) -> str:
    """sha256 hex digest of `data`."""
    raise NotImplementedError


def chunk_id(document_id: str, position: int) -> str:
    """Deterministic id from `document_id` and `position` (same inputs -> same id), so
    re-indexing upserts instead of duplicating."""
    raise NotImplementedError


def plan_sync(sources: Sequence[SourceDocument], known: Sequence[DocumentRecord]) -> SyncPlan:
    """Compare the source listing with the store.

    A document is `unchanged` only if its hash equals the stored one AND its status is
    `indexed`; a failed document is retried even if the hash is the same; a changed hash goes to
    `to_index`; stored ids missing from `sources` go to `to_delete`. Pure function, no I/O.
    """
    raise NotImplementedError
