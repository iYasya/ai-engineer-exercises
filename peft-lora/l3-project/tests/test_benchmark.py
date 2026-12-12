"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_measure_regression_runs_base_and_tuned_for_each_task() -> None:
    pytest.skip(TODO)


def test_measure_regression_passes_limit_200_to_every_run() -> None:
    pytest.skip(TODO)


def test_measure_regression_delta_is_tuned_minus_base() -> None:
    pytest.skip(TODO)


def test_measure_regression_rejects_empty_tasks_and_missing_adapter() -> None:
    pytest.skip(TODO)


def test_render_regression_puts_biggest_loss_first() -> None:
    pytest.skip(TODO)
