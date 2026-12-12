"""Test plan: Idempotency-Key and 202 + job (use `client`, `llm`)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_post_generation_is_202_with_location_to_job() -> None:
    pytest.skip(TODO)


def test_job_status_has_poll_interval_until_done_then_result() -> None:
    pytest.skip(TODO)


def test_same_key_and_body_replays_response_without_new_llm_call() -> None:
    """`llm.calls` stays at 1 after the retry."""
    pytest.skip(TODO)


def test_same_key_with_different_body_is_422() -> None:
    pytest.skip(TODO)


def test_missing_idempotency_key_is_422() -> None:
    pytest.skip(TODO)
