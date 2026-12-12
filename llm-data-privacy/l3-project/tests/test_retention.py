"""Criterion 3: daily retention with a configurable period."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_config_reads_retention_days_from_env() -> None:
    pytest.skip(TODO)


def test_config_rejects_missing_or_invalid_days() -> None:
    pytest.skip(TODO)


def test_old_content_is_removed_and_metadata_kept() -> None:
    pytest.skip(TODO)


def test_row_at_the_boundary_is_kept() -> None:
    pytest.skip(TODO)


def test_recent_rows_are_untouched() -> None:
    pytest.skip(TODO)


def test_second_run_removes_nothing() -> None:
    pytest.skip(TODO)


def test_changing_config_changes_what_is_removed() -> None:
    pytest.skip(TODO)


def test_naive_now_is_rejected() -> None:
    pytest.skip(TODO)


def test_daily_job_runs_now_and_after_each_utc_midnight() -> None:
    """`run_daily` with a fake clock and a recording `sleep`, `max_runs=3`."""
    pytest.skip(TODO)


def test_daily_job_survives_a_failing_run() -> None:
    pytest.skip(TODO)


def test_partitions_to_drop_picks_only_fully_expired_months() -> None:
    pytest.skip(TODO)


def test_partitions_to_drop_rejects_unparseable_names() -> None:
    pytest.skip(TODO)


def test_drop_partition_sql_validates_the_name() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_old_partitions_are_dropped_not_deleted_from() -> None:
    """Needs `docker compose up -d`; check pg_class/pg_inherits, not a row count."""
    pytest.skip(TODO)


@pytest.mark.integration
def test_postgres_store_erases_metadata_and_content_rows() -> None:
    """Needs `docker compose up -d`; `PostgresStore.delete_user` empties both tables."""
    pytest.skip(TODO)
