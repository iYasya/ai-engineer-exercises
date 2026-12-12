"""Criteria (3, 4): the sensor, the local docker compose stack and CI. Needs
`docker compose up -d --wait`; deselected by default, run with `uv run pytest -m integration`."""

from __future__ import annotations

import pytest

TODO = "not written yet"

pytestmark = pytest.mark.integration


def test_documents_table_source_reads_only_rows_newer_than_the_watermark() -> None:
    pytest.skip(TODO)


def test_github_issues_source_follows_link_header_pagination() -> None:
    """Recorded issues pages (`tests/fixtures/`) behind an `httpx2.MockTransport`, no live API."""
    pytest.skip(TODO)


def test_docs_files_source_reads_markdown_from_minio() -> None:
    pytest.skip(TODO)


def test_postgres_warehouse_merge_is_idempotent() -> None:
    pytest.skip(TODO)


def test_full_pipeline_on_fixture_dataset_loads_zero_rows_on_second_run() -> None:
    """What CI runs: the `documents` rows, recorded issues pages and docs Markdown pages from
    `tests/fixtures/`, run twice; the second run loads 0 rows for each source."""
    pytest.skip(TODO)


def test_minio_sensor_does_not_skip_or_repeat_files_after_restart() -> None:
    """Criterion (3): the cursor survives an orchestrator restart."""
    pytest.skip(TODO)
