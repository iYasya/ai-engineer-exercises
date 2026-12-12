"""Backfill by day partition."""

from __future__ import annotations

from datetime import date, datetime

from kb_pipeline.models import LoadStats
from kb_pipeline.sources import Source
from kb_pipeline.warehouse import Warehouse


def day_bounds(day: date) -> tuple[datetime, datetime]:
    """`(since, until)` for one UTC day, matching `Source.fetch`'s `since < updated_at <= until`:
    `since` is the last instant of the previous day, `until` the last instant of `day`
    (use microsecond precision)."""
    raise NotImplementedError


def days_in_range(start: date, end: date) -> list[date]:
    """Every date from `start` to `end` inclusive, ascending. `ValueError` if `end < start`."""
    raise NotImplementedError


def backfill(source: Source, warehouse: Warehouse, start: date, end: date) -> list[LoadStats]:
    """Rebuild the day partitions `start..end` (inclusive) of one source, one `LoadStats` per day.

    For each day fetch that day's window and call `warehouse.replace_partition`, so rerunning any
    range, in any order, in parts or at once, ends in the same rows (same counts and content
    hashes) and never touches days outside the range, except to drop the old row of a key whose
    `updated_at` moved into the range (see `Warehouse.replace_partition`). A day with no records
    becomes an empty partition. It does not move the incremental watermark.
    """
    raise NotImplementedError
