"""Report queries as plain `select()` statements, so tests can run `EXPLAIN` on them.

Each function only builds the statement; the repository executes it.
"""

from __future__ import annotations

import uuid
from dataclasses import dataclass
from typing import Any

from sqlalchemy import Select


@dataclass(frozen=True, slots=True)
class UserDocumentCount:
    user_id: uuid.UUID
    email: str
    document_count: int


def owner_documents_stmt(owner_id: uuid.UUID, *, limit: int, offset: int) -> Select[Any]:
    """The owner's documents, newest first, paginated: `WHERE owner_id = :id ORDER BY
    created_at DESC LIMIT/OFFSET`. Must be served by the composite (owner_id, created_at) index.
    """
    raise NotImplementedError


def metadata_contains_stmt(owner_id: uuid.UUID, fragment: dict[str, Any]) -> Select[Any]:
    """The owner's documents whose JSONB `metadata` contains `fragment` (the `@>` operator).

    Must be served by the GIN index. An empty `fragment` matches every document.
    """
    raise NotImplementedError


def latest_document_per_user_stmt() -> Select[Any]:
    """Each user's most recent document, via a CTE and
    `row_number() over (partition by owner_id order by created_at desc)`, keeping row 1.
    Users without documents do not appear. Ties on `created_at` break by `id`, so the result is
    deterministic.
    """
    raise NotImplementedError


def document_counts_stmt(*, min_documents: int = 0) -> Select[Any]:
    """Documents per user: `users LEFT JOIN documents ... GROUP BY users.id HAVING count >=
    :min_documents`. Users with no documents appear with a count of 0 (so `count(documents.id)`,
    not `count(*)`). Ordered by count descending, then email. Columns match `UserDocumentCount`.
    """
    raise NotImplementedError
