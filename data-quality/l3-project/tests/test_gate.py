"""Test plan: versioned suites, the blocking gate, quarantine and the daily report."""

from __future__ import annotations

from pathlib import Path

import pytest

TODO = "not written yet"


def test_every_boundary_has_a_suite_with_versioned_checks() -> None:
    """RAW, PARSED and CHUNKS each have at least one check; every check has a version."""
    pytest.skip(TODO)


def test_registering_a_changed_check_requires_a_higher_version() -> None:
    pytest.skip(TODO)


def test_old_check_versions_stay_in_history() -> None:
    pytest.skip(TODO)


def test_failing_blocking_check_raises_publish_blocked_before_index_write() -> None:
    """Use a fake index that records writes: nothing is written when the gate blocks."""
    pytest.skip(TODO)


def test_failing_warning_check_does_not_block() -> None:
    pytest.skip(TODO)


def test_clean_rows_exclude_every_quarantined_row() -> None:
    pytest.skip(TODO)


def test_quarantine_entry_has_check_name_version_reason_and_payload() -> None:
    pytest.skip(TODO)


def test_row_failing_two_checks_is_quarantined_once_per_check() -> None:
    pytest.skip(TODO)


def test_dataset_level_failure_blocks_without_quarantining_rows() -> None:
    pytest.skip(TODO)


def test_sqlite_quarantine_round_trips_entries_and_counts(tmp_path: Path) -> None:
    """Same behaviour as `InMemoryQuarantine`, on a file in `tmp_path`, survives reopening."""
    pytest.skip(TODO)


def test_daily_report_counts_match_quarantine_per_check() -> None:
    pytest.skip(TODO)


def test_daily_report_lists_checks_that_did_not_run() -> None:
    pytest.skip(TODO)


def test_daily_report_counts_only_rejections_of_that_utc_day() -> None:
    """Entries from the day before must not leak into today's counts."""
    pytest.skip(TODO)
