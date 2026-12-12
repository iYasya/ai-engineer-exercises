"""Test plan, criterion (1): incremental loading. Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_first_run_loads_all_records() -> None:
    pytest.skip(TODO)


def test_rerun_without_source_changes_loads_zero_rows() -> None:
    """Assert `stats.loaded == 0` for each of the three sources."""
    pytest.skip(TODO)


def test_changed_record_is_updated_not_duplicated() -> None:
    pytest.skip(TODO)


def test_new_record_is_inserted_on_next_run() -> None:
    pytest.skip(TODO)


def test_records_sharing_the_watermark_timestamp_are_loaded_exactly_once() -> None:
    pytest.skip(TODO)


def test_watermark_does_not_advance_when_fetch_fails() -> None:
    pytest.skip(TODO)


def test_watermark_does_not_advance_when_merge_fails() -> None:
    pytest.skip(TODO)


def test_unchanged_content_with_newer_timestamp_on_the_same_day_is_not_rewritten() -> None:
    pytest.skip(TODO)


def test_unchanged_content_moved_to_another_day_moves_partition() -> None:
    pytest.skip(TODO)


def test_watermark_never_moves_backwards() -> None:
    pytest.skip(TODO)
