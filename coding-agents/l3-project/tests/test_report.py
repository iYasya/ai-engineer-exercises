"""Test plan: failure taxonomy and the confirmed change (project criterion 4)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_solved_run_has_no_failure() -> None:
    pytest.skip(TODO)


def test_budget_stop_is_over_budget() -> None:
    pytest.skip(TODO)


def test_max_turns_or_repeated_tool_call_is_looped() -> None:
    pytest.skip(TODO)


def test_no_commit_is_no_change() -> None:
    pytest.skip(TODO)


def test_other_tests_broken_is_broke_other_tests() -> None:
    pytest.skip(TODO)


def test_missing_file_reads_are_file_not_found() -> None:
    """Build `ToolCall`s with `error` set, as `AuditLog.record_failure` leaves them."""
    pytest.skip(TODO)


def test_failure_table_has_a_row_for_every_failure_kind_including_no_change() -> None:
    pytest.skip(TODO)


def test_failure_counts_only_cover_unsolved_records() -> None:
    pytest.skip(TODO)


def test_failure_counts_include_every_kind_with_zero() -> None:
    """Records with only LOOPED failures: all six `FailureKind` keys are present, five of them 0."""
    pytest.skip(TODO)


def test_compare_reports_deltas_between_two_runs() -> None:
    pytest.skip(TODO)


def test_compare_rejects_different_k_or_attempts() -> None:
    pytest.skip(TODO)


def test_compare_reports_nan_when_cost_is_none() -> None:
    pytest.skip(TODO)


def test_context_file_change_is_measured_by_rerunning_the_same_eval_with_fake_agent() -> None:
    pytest.skip(TODO)
