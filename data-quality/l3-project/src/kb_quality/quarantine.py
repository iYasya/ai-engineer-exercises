"""Quarantine: rejected records with the reason."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import UTC, date
from pathlib import Path
from typing import Protocol

from kb_quality.models import Boundary, QuarantineEntry


class QuarantineStore(Protocol):
    def add(self, entries: Sequence[QuarantineEntry]) -> None: ...

    def entries(self, run_id: str | None = None) -> Sequence[QuarantineEntry]: ...

    def counts_by_check(self, boundary: Boundary, day: date | None = None) -> dict[str, int]:
        """Rejected rows per check name for one boundary; with `day`, only entries whose
        `rejected_at` falls on that UTC date (what the daily report needs)."""
        ...


class InMemoryQuarantine:
    """Working fake for tests. Your real store (SQLite or PostgreSQL table) implements the same
    Protocol; the table needs an index that makes the daily report cheap."""

    def __init__(self) -> None:
        self._entries: list[QuarantineEntry] = []

    def add(self, entries: Sequence[QuarantineEntry]) -> None:
        self._entries.extend(entries)

    def entries(self, run_id: str | None = None) -> Sequence[QuarantineEntry]:
        return [e for e in self._entries if run_id is None or e.run_id == run_id]

    def counts_by_check(self, boundary: Boundary, day: date | None = None) -> dict[str, int]:
        counts: dict[str, int] = {}
        for e in self._entries:
            if e.boundary == boundary and (
                day is None or e.rejected_at.astimezone(UTC).date() == day
            ):
                counts[e.check_name] = counts.get(e.check_name, 0) + 1
        return counts


class SqliteQuarantine:
    """The real quarantine table on stdlib `sqlite3` (swap for PostgreSQL if you like).

    `__init__` creates the table if missing: one row per `QuarantineEntry` (payload as JSON,
    `rejected_at` as ISO 8601 with offset) and an index on `(boundary, rejected_at)` for the
    daily report. Implements `QuarantineStore`; `entries` returns them in insertion order.
    """

    def __init__(self, path: Path) -> None:
        self.path = path
        raise NotImplementedError

    def add(self, entries: Sequence[QuarantineEntry]) -> None:
        raise NotImplementedError

    def entries(self, run_id: str | None = None) -> Sequence[QuarantineEntry]:
        raise NotImplementedError

    def counts_by_check(self, boundary: Boundary, day: date | None = None) -> dict[str, int]:
        raise NotImplementedError
