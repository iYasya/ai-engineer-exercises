"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_health_is_ok_without_touching_dependencies() -> None:
    pytest.skip(TODO)


def test_ready_is_200_when_all_checks_pass() -> None:
    pytest.skip(TODO)


def test_ready_is_503_and_names_the_failing_dependency() -> None:
    pytest.skip(TODO)


def test_ready_treats_a_hanging_or_raising_check_as_down() -> None:
    pytest.skip(TODO)


def test_upload_returns_202_and_enqueues_one_job() -> None:
    pytest.skip(TODO)


def test_upload_job_carries_trace_context() -> None:
    pytest.skip(TODO)


def test_upload_returns_503_when_queue_is_unavailable() -> None:
    pytest.skip(TODO)


def test_upload_rejects_empty_and_oversized_files() -> None:
    pytest.skip(TODO)
