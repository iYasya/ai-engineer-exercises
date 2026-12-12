"""Test plan: queue, restart survival and the time limit (`FakeVideoGenerator`)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_run_once_on_empty_queue_returns_none() -> None:
    pytest.skip(TODO)


def test_successful_job_writes_video_and_metadata() -> None:
    """Use `FakeVideoEncoder`, `RecordingNotifier` and a fixed clock."""
    pytest.skip(TODO)


def test_queued_and_running_jobs_survive_worker_restart() -> None:
    """Use `store.simulate_restart()`, then `Worker.recover`."""
    pytest.skip(TODO)


def test_orphaned_running_job_is_requeued_then_failed_after_max_attempts() -> None:
    pytest.skip(TODO)


def test_job_over_time_limit_moves_to_failed() -> None:
    """Use `FakeVideoGenerator(delay=...)`."""
    pytest.skip(TODO)


def test_generation_error_fails_the_job_and_worker_keeps_running() -> None:
    """Use `fail_next`."""
    pytest.skip(TODO)


def test_two_workers_never_claim_the_same_job() -> None:
    pytest.skip(TODO)


def test_sqlite_store_persists_jobs_across_instances() -> None:
    pytest.skip(TODO)
