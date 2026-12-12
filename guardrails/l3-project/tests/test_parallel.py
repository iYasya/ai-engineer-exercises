"""Test plan: input rails run in parallel with generation and cancel it (criterion 3)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_input_rails_run_concurrently_with_each_other_and_with_generation() -> None:
    """Hint: three rails of 50 ms each finish in about 50 ms, not 150 ms."""
    pytest.skip(TODO)


def test_blocking_input_rail_cancels_the_running_generation() -> None:
    pytest.skip(TODO)


def test_generation_is_awaited_after_cancel_so_no_task_leaks() -> None:
    pytest.skip(TODO)


def test_allowed_input_returns_the_completion_after_output_rails() -> None:
    pytest.skip(TODO)


def test_percentile_matches_known_values() -> None:
    pytest.skip(TODO)


def test_percentile_rejects_empty_input_and_bad_q() -> None:
    pytest.skip(TODO)


def test_added_p95_is_computed_from_baseline_and_guarded_runs() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_measured_added_p95_with_real_classifier_is_at_most_150_ms() -> None:
    """The acceptance measurement (criterion 3): 100 requests through `measure_added_latency`
    with real rails and a real generation, compared with the same 100 requests without rails;
    asserts added p95 <= 150 ms and prints the baseline / guarded / added table."""
    pytest.skip(TODO)
