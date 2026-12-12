"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_batches_respect_batch_size_and_keep_order() -> None:
    pytest.skip(TODO)


def test_rate_limit_is_retried_then_succeeds() -> None:
    pytest.skip(TODO)


def test_rate_limit_beyond_max_retries_is_raised() -> None:
    pytest.skip(TODO)


def test_retry_honours_retry_after_without_real_sleep() -> None:
    pytest.skip(TODO)


def test_empty_input_returns_empty_matrix_with_right_width() -> None:
    pytest.skip(TODO)
