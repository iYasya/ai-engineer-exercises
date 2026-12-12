"""Test plan, criterion (3): retries, failure isolation and the sensor wiring. No orchestrator
needed except for the last test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_retry_succeeds_after_transient_source_error() -> None:
    """`FakeSource.fail_next(2)` with `max_attempts=3`; check `SourceRun.attempts == 3`."""
    pytest.skip(TODO)


def test_retry_gives_up_after_max_attempts_and_reraises_last_error() -> None:
    pytest.skip(TODO)


def test_non_source_errors_are_not_retried() -> None:
    pytest.skip(TODO)


def test_backoff_grows_exponentially_using_injected_sleep() -> None:
    pytest.skip(TODO)


def test_failing_source_does_not_block_other_sources() -> None:
    """`issues` fails permanently; `documents` and `docs_files` still load and go downstream."""
    pytest.skip(TODO)


def test_failed_source_keeps_its_watermark_and_has_no_downstream_step() -> None:
    pytest.skip(TODO)


def test_run_pipeline_returns_one_run_per_source_in_input_order() -> None:
    pytest.skip(TODO)


def test_failed_source_recovers_on_the_next_run() -> None:
    """After the source is healthy again, the next run loads everything it missed."""
    pytest.skip(TODO)


def test_process_downstream_reads_only_its_own_source() -> None:
    pytest.skip(TODO)


def test_dagster_definitions_have_partitioned_loaders_retries_and_sensor() -> None:
    """`pytest.importorskip("dagster")` (needs `uv sync --extra orchestrator`); check that each
    downstream asset depends only on its own loader, so one failed source blocks only itself."""
    pytest.skip(TODO)
