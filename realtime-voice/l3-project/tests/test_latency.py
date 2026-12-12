"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_turn_latency_is_speech_end_to_first_audio() -> None:
    """Criterion 2."""
    pytest.skip(TODO)


def test_turn_latency_is_none_until_both_timestamps_exist() -> None:
    pytest.skip(TODO)


def test_p50_and_p95_nearest_rank() -> None:
    pytest.skip(TODO)


def test_percentile_without_turns_raises() -> None:
    pytest.skip(TODO)


def test_stage_durations_sum_to_turn_latency() -> None:
    pytest.skip(TODO)


def test_over_budget_lists_offending_stages() -> None:
    """Budget is broken down by stage."""
    pytest.skip(TODO)


def test_dashboard_shows_p50_p95_and_stage_breakdown() -> None:
    pytest.skip(TODO)
