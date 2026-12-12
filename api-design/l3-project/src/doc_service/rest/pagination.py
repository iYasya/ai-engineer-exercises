"""Keyset (cursor) pagination with an opaque `next_cursor`."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from doc_service.models import Document

SortField = Literal["created_at", "title"]


@dataclass(frozen=True, slots=True)
class Page:
    items: list[Document]
    next_cursor: str | None


def encode_cursor(sort: SortField, last_value: str, last_id: str) -> str:
    """Opaque (base64url) token for the last row of a page. Clients must not parse it."""
    raise NotImplementedError


def decode_cursor(cursor: str) -> tuple[SortField, str, str]:
    """Inverse of `encode_cursor`. Raise `InvalidArgumentError` for a bad token."""
    raise NotImplementedError


def paginate(
    documents: list[Document],
    *,
    limit: int,
    cursor: str | None = None,
    sort: SortField = "created_at",
    title_contains: str | None = None,
) -> Page:
    """Keyset page over `documents`: sort by (`sort`, `id`), filter first, then take rows strictly
    after the cursor. `next_cursor` is None on the last page. Rows inserted during paging must not
    cause duplicates or gaps (unlike offset). `limit` is 1..100, else `InvalidArgumentError`."""
    raise NotImplementedError


def offset_paginate(documents: list[Document], *, limit: int, offset: int) -> list[Document]:
    """Deliberately naive offset paging, kept only to demonstrate duplicates and gaps in a test."""
    raise NotImplementedError
