"""Test plan: the load-test harness, driven with FakeClock (no real time)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_percentile_nearest_rank_known_values() -> None:
    pytest.skip(TODO)


def test_percentile_rejects_empty_and_out_of_range() -> None:
    pytest.skip(TODO)


def test_percentile_does_not_mutate_input() -> None:
    pytest.skip(TODO)


def test_runs_exactly_total_requests() -> None:
    pytest.skip(TODO)


def test_never_exceeds_configured_concurrency() -> None:
    pytest.skip(TODO)


def test_errors_and_timeouts_are_counted_without_latency() -> None:
    pytest.skip(TODO)


def test_error_rate_is_zero_when_nothing_ran() -> None:
    pytest.skip(TODO)


def test_invalid_config_raises() -> None:
    pytest.skip(TODO)
