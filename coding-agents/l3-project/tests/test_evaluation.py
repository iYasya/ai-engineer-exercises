"""Test plan: eval harness with hidden tests (project criterion 3)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_pass_at_k_known_values() -> None:
    pytest.skip(TODO)


def test_pass_hat_k_known_values() -> None:
    pytest.skip(TODO)


def test_pass_hat_k_is_never_above_pass_at_k() -> None:
    pytest.skip(TODO)


def test_invalid_k_n_successes_raise_value_error() -> None:
    pytest.skip(TODO)


def test_run_eval_runs_every_task_attempts_times() -> None:
    pytest.skip(TODO)


def test_run_eval_is_ordered_by_task_and_attempt() -> None:
    pytest.skip(TODO)


def test_run_eval_respects_concurrency_limit() -> None:
    pytest.skip(TODO)


def test_crash_in_one_attempt_is_an_unsolved_record_not_an_abort() -> None:
    pytest.skip(TODO)


def test_hidden_tests_path_is_not_in_the_agents_workdir() -> None:
    pytest.skip(TODO)


def test_unsolved_records_are_classified_with_the_graders_broke_other_tests() -> None:
    """`FakeGrader({("t1", 0): Grade(solved=False, broke_other_tests=True)})`."""
    pytest.skip(TODO)


def test_summary_cost_per_solved_includes_failed_attempts() -> None:
    pytest.skip(TODO)


def test_summary_cost_per_solved_is_none_when_nothing_solved() -> None:
    pytest.skip(TODO)


def test_summary_median_duration_is_per_task_median_of_attempt_means() -> None:
    pytest.skip(TODO)


def test_summary_pass_at_1_equals_solve_rate() -> None:
    pytest.skip(TODO)


def test_summary_rejects_empty_or_uneven_records() -> None:
    pytest.skip(TODO)


def test_twenty_task_set_has_unique_ids_and_hidden_tests() -> None:
    pytest.skip(TODO)
