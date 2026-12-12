"""Test plan: metrics."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_percentiles_are_none_without_samples() -> None:
    pytest.skip(TODO)


def test_p50_and_p95_by_nearest_rank() -> None:
    pytest.skip(TODO)


def test_negative_ttfa_is_rejected() -> None:
    pytest.skip(TODO)


def test_hit_rate_is_hits_over_lookups_and_zero_without_lookups() -> None:
    pytest.skip(TODO)


def test_counters_are_consistent_under_concurrent_recording() -> None:
    pytest.skip(TODO)
