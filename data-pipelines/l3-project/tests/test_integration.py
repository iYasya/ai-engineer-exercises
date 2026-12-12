"""Criterion (4): the local docker compose stack and CI. Needs `docker compose up -d --wait`;
deselected by default, run with `uv run pytest -m integration`."""

from __future__ import annotations

import pytest

TODO = "not written yet"

pytestmark = pytest.mark.integration


def test_postgres_article_source_reads_only_rows_newer_than_the_watermark() -> None:
    pytest.skip(TODO)


def test_ticket_api_source_follows_pagination() -> None:
    """Use a local stub HTTP server or recorded fixtures, not a real ticket system."""
    pytest.skip(TODO)


def test_s3_file_source_reads_files_from_minio() -> None:
    pytest.skip(TODO)


def test_postgres_warehouse_merge_is_idempotent() -> None:
    pytest.skip(TODO)


def test_full_pipeline_on_fixture_dataset_loads_zero_rows_on_second_run() -> None:
    """What CI runs: all three sources from `tests/fixtures/`, run twice."""
    pytest.skip(TODO)


def test_minio_sensor_does_not_skip_or_repeat_files_after_restart() -> None:
    pytest.skip(TODO)
