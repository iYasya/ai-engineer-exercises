"""Sources: where records come from. Real ones are `integration`; tests use `FakeSource`."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import datetime
from typing import Protocol

from kb_pipeline.hashing import content_hash
from kb_pipeline.models import Record


class SourceError(Exception):
    """A source failed to read (network, auth, missing table). Retryable by the orchestrator."""


class Source(Protocol):
    name: str

    def fetch(self, since: datetime | None, until: datetime | None = None) -> Sequence[Record]:
        """Records with `since < updated_at <= until` (`None` = unbounded), sorted by
        `(updated_at, key)`. `since` is exclusive so a stored watermark is never re-read.
        Raises `SourceError` on failure.
        """
        ...


class FakeSource:
    """In-memory source with change, delete and failure hooks (test infrastructure, already
    working; `upsert` calls `hashing.content_hash`, so implement that first)."""

    def __init__(self, name: str, records: Sequence[Record] = ()) -> None:
        self.name = name
        self._records: dict[str, Record] = {r.key: r for r in records}
        self._failures = 0
        self.fetch_calls = 0

    def upsert(self, key: str, content: str, updated_at: datetime) -> Record:
        """Create or change one record, the way a source system would."""
        record = Record(
            source=self.name,
            key=key,
            updated_at=updated_at,
            content=content,
            content_hash=content_hash(content),
        )
        self._records[key] = record
        return record

    def delete(self, key: str) -> None:
        """Remove one record physically, the way a source `DELETE` would."""
        del self._records[key]

    def fail_next(self, n: int = 1) -> None:
        """The next `n` calls to `fetch` raise `SourceError`."""
        self._failures = n

    def fetch(self, since: datetime | None, until: datetime | None = None) -> Sequence[Record]:
        self.fetch_calls += 1
        if self._failures > 0:
            self._failures -= 1
            raise SourceError(f"{self.name}: simulated failure")
        rows = [
            r
            for r in self._records.values()
            if (since is None or r.updated_at > since) and (until is None or r.updated_at <= until)
        ]
        return sorted(rows, key=lambda r: (r.updated_at, r.key))


class DocumentsTableSource:
    """The sql-postgres `documents` table via psycopg (`integration`); the columns are the ones
    of that project's canonical table (key = the primary key, content = the text column)."""

    name = "documents"

    def __init__(self, dsn: str) -> None:
        self.dsn = dsn

    def fetch(self, since: datetime | None, until: datetime | None = None) -> Sequence[Record]:
        """Parameterised `WHERE updated_at > %s AND updated_at <= %s ORDER BY updated_at, id`."""
        raise NotImplementedError


class GithubIssuesSource:
    """Issues of `fastapi/fastapi` from the GitHub REST API via httpx2, following the `Link`
    header pagination (`integration`; tests and CI use recorded pages from `tests/fixtures/`,
    served by an `httpx2.MockTransport`, never the live API)."""

    name = "issues"

    def __init__(self, base_url: str = "https://api.github.com", token: str | None = None) -> None:
        self.base_url = base_url
        self.token = token

    def fetch(self, since: datetime | None, until: datetime | None = None) -> Sequence[Record]:
        """Pass `since` as the API's `since` parameter (GitHub treats it as inclusive, so drop
        rows with `updated_at <= since` yourself); key = issue number; map HTTP errors, including
        rate limiting, to `SourceError`."""
        raise NotImplementedError


class DocsFilesSource:
    """FastAPI docs Markdown pages in a MinIO (S3) bucket; `updated_at` is the object's
    `LastModified`, key = the object key."""

    name = "docs_files"

    def __init__(self, endpoint_url: str, bucket: str, prefix: str = "") -> None:
        self.endpoint_url = endpoint_url
        self.bucket = bucket
        self.prefix = prefix

    def fetch(self, since: datetime | None, until: datetime | None = None) -> Sequence[Record]:
        """List objects under `prefix`, keep those in the window, download and decode as UTF-8."""
        raise NotImplementedError
