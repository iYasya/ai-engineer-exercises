"""Test plan: broken-prompt rollback drill, end to end with fakes (criterion 4).

Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_broken_prompt_is_caught_at_5_percent_and_rolled_back() -> None:
    pytest.skip(TODO)


def test_rollback_restores_previous_bundle_for_all_users() -> None:
    pytest.skip(TODO)


def test_rollback_takes_under_a_minute_of_clock_time_and_zero_model_calls() -> None:
    pytest.skip(TODO)


def test_healthy_candidate_reaches_100_percent_and_becomes_baseline() -> None:
    pytest.skip(TODO)


def test_release_log_shows_who_rolled_out_and_who_or_what_rolled_back() -> None:
    pytest.skip(TODO)


def test_releasectl_rollback_command_exits_zero_and_logs_actor() -> None:
    pytest.skip(TODO)
