"""Test plan, criterion (2): day partitions and deterministic backfill."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_records_land_in_the_partition_of_their_updated_at_day() -> None:
    pytest.skip(TODO)


def test_day_bounds_cover_exactly_one_utc_day() -> None:
    pytest.skip(TODO)


def test_days_in_range_is_inclusive_and_rejects_reversed_range() -> None:
    pytest.skip(TODO)


def test_backfill_of_any_range_matches_incremental_result() -> None:
    """Compare `hashing.snapshot` (row counts and fingerprints) of both warehouses."""
    pytest.skip(TODO)


def test_backfill_twice_gives_identical_snapshot() -> None:
    pytest.skip(TODO)


def test_backfill_in_two_halves_equals_backfill_at_once() -> None:
    pytest.skip(TODO)


def test_rebackfilling_one_day_leaves_other_days_untouched() -> None:
    pytest.skip(TODO)


def test_backfill_removes_rows_deleted_from_the_source_for_that_day() -> None:
    """Use `FakeSource.delete`."""
    pytest.skip(TODO)


def test_backfill_of_a_key_that_moved_day_keeps_one_row_per_key() -> None:
    """The key's old row (outside the range) is removed, so `(source, key)` stays unique."""
    pytest.skip(TODO)


def test_backfill_does_not_move_the_watermark() -> None:
    pytest.skip(TODO)


def test_content_hash_is_stable_and_ignores_line_endings() -> None:
    pytest.skip(TODO)


def test_partition_fingerprint_ignores_row_order() -> None:
    pytest.skip(TODO)
