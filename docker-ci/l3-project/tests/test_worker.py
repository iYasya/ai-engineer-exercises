"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_worker_processes_queued_job() -> None:
    pytest.skip(TODO)


def test_reprocessing_the_same_job_does_not_duplicate_rows() -> None:
    pytest.skip(TODO)


def test_worker_survives_a_failing_job_and_continues() -> None:
    pytest.skip(TODO)


def test_worker_retries_when_llm_is_unavailable_then_dead_letters() -> None:
    pytest.skip(TODO)


def test_worker_finishes_current_job_on_stop_signal() -> None:
    pytest.skip(TODO)


def test_worker_logs_carry_the_request_id_of_the_upload() -> None:
    pytest.skip(TODO)
