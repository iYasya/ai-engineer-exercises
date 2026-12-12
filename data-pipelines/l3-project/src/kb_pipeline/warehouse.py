"""Target storage: day-partitioned rows, plus the watermark per source."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import date, datetime
from typing import Protocol

from kb_pipeline.models import Record


class Warehouse(Protocol):
    """Rows live at `(source, key)`, grouped into day partitions."""

    def get_versions(self, source: str, keys: Sequence[str]) -> dict[str, tuple[str, date]]:
        """`{key: (content_hash, day)}` for the keys that exist; missing keys are absent."""
        ...

    def merge(self, records: Sequence[Record]) -> tuple[int, int]:
        """Upsert by `(source, key)`. Returns `(inserted, updated)`. A record whose `updated_at`
        moves to another day leaves its old partition. Rewriting identical rows is a no-op."""
        ...

    def replace_partition(self, source: str, day: date, records: Sequence[Record]) -> None:
        """Make the `(source, day)` partition contain exactly `records`. This is what a backfill
        uses. Keys stay unique per source (the `(source, key)` primary key): if a record's key
        still lives in another day of the same source (its `updated_at` moved), that old row is
        removed. Apart from such moved keys, no other partition is touched. `ValueError` if a
        record belongs to another source or day."""
        ...

    def read(self, source: str | None = None, day: date | None = None) -> list[Record]:
        """All rows, optionally for one source and/or day, sorted by `(source, day, key)`."""
        ...


class WatermarkStore(Protocol):
    def get(self, source: str) -> datetime | None:
        """The stored watermark, `None` before the first successful load."""
        ...

    def set(self, source: str, value: datetime) -> None:
        """Advance the watermark. Never moves it backwards."""
        ...


class InMemoryWatermarks:
    """Implement `WatermarkStore` in memory (unit-test double; the real one is a Postgres table)."""

    def get(self, source: str) -> datetime | None:
        raise NotImplementedError

    def set(self, source: str, value: datetime) -> None:
        raise NotImplementedError


class InMemoryWarehouse:
    """Implement `Warehouse` in memory (unit-test double). Implement this first: every other
    test depends on it."""

    def get_versions(self, source: str, keys: Sequence[str]) -> dict[str, tuple[str, date]]:
        raise NotImplementedError

    def merge(self, records: Sequence[Record]) -> tuple[int, int]:
        raise NotImplementedError

    def replace_partition(self, source: str, day: date, records: Sequence[Record]) -> None:
        raise NotImplementedError

    def read(self, source: str | None = None, day: date | None = None) -> list[Record]:
        raise NotImplementedError


class PostgresWarehouse:
    """`kb_documents` table partitioned by day, plus `kb_watermarks` (`integration`).
    Implements both `Warehouse` and `WatermarkStore`; see `db/schema.sql`."""

    def __init__(self, dsn: str) -> None:
        self.dsn = dsn

    def get_versions(self, source: str, keys: Sequence[str]) -> dict[str, tuple[str, date]]:
        raise NotImplementedError

    def merge(self, records: Sequence[Record]) -> tuple[int, int]:
        """`INSERT ... ON CONFLICT (source, key) DO UPDATE ... WHERE content_hash differs`."""
        raise NotImplementedError

    def replace_partition(self, source: str, day: date, records: Sequence[Record]) -> None:
        raise NotImplementedError

    def read(self, source: str | None = None, day: date | None = None) -> list[Record]:
        raise NotImplementedError

    def get(self, source: str) -> datetime | None:
        raise NotImplementedError

    def set(self, source: str, value: datetime) -> None:
        raise NotImplementedError
