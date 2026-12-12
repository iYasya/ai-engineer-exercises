"""Test plan: sticky canary 5/25/100 through OpenFeature (criterion 2).

Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_bucket_is_stable_across_calls_and_processes() -> None:
    pytest.skip(TODO)


def test_bucket_is_uniform_enough_over_many_users() -> None:
    pytest.skip(TODO)


def test_assignment_is_sticky_for_a_user_within_a_stage() -> None:
    pytest.skip(TODO)


def test_users_in_5_percent_stay_in_at_25_and_100() -> None:
    pytest.skip(TODO)


def test_observed_share_is_close_to_stage_percent() -> None:
    pytest.skip(TODO)


def test_advance_walks_shadow_5_25_100_done() -> None:
    pytest.skip(TODO)


def test_advance_at_100_makes_candidate_the_baseline() -> None:
    pytest.skip(TODO)


def test_advance_from_idle_done_or_rolled_back_raises() -> None:
    pytest.skip(TODO)


def test_start_while_running_raises() -> None:
    pytest.skip(TODO)


def test_rollback_returns_everyone_to_baseline_without_restart() -> None:
    pytest.skip(TODO)


def test_rollback_is_idempotent() -> None:
    pytest.skip(TODO)


def test_reload_applies_a_rollback_written_by_another_process() -> None:
    pytest.skip(TODO)


def test_assignments_go_through_the_openfeature_client() -> None:
    pytest.skip(TODO)
