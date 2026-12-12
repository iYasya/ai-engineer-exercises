"""Content hashes: the basis of "same result" checks and of skipping unchanged rows."""

from __future__ import annotations

from collections.abc import Iterable
from datetime import date

from kb_pipeline.models import Record


def content_hash(content: str) -> str:
    """Stable hex digest of `content`.

    Must be deterministic across processes and machines (so not the builtin `hash`) and must not
    depend on line endings: `"a\\r\\nb"` and `"a\\nb"` hash the same. Different content gives a
    different hash.
    """
    raise NotImplementedError


def partition_fingerprint(records: Iterable[Record]) -> str:
    """One digest for a whole partition, independent of the order of `records`.

    Built from each record's `(key, content_hash)`. Two partitions with the same rows give the same
    fingerprint; this is what a backfill test compares to prove "same result".
    """
    raise NotImplementedError


def snapshot(records: Iterable[Record]) -> dict[date, tuple[int, str]]:
    """`{day: (row_count, partition_fingerprint)}` for the given records.

    Used by tests to compare two warehouse states (before and after a backfill).
    """
    raise NotImplementedError
