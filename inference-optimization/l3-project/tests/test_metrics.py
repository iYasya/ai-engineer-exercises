"""Test plan: metrics on hand-built `RequestResult`s."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_percentile_interpolates_and_rejects_empty_input() -> None:
    pytest.skip(TODO)


def test_ttft_is_first_token_minus_arrival() -> None:
    pytest.skip(TODO)


def test_tpot_excludes_the_first_token() -> None:
    pytest.skip(TODO)


def test_itl_is_the_gap_distribution_not_the_mean() -> None:
    """One long stall must show up in ITL p95/max while TPOT barely moves."""
    pytest.skip(TODO)


def test_request_over_ttft_or_itl_slo_does_not_count_as_good() -> None:
    pytest.skip(TODO)


def test_errored_request_never_counts_as_good() -> None:
    pytest.skip(TODO)


def test_goodput_is_below_throughput_when_some_requests_miss_the_slo() -> None:
    pytest.skip(TODO)


def test_cost_per_1m_tokens_from_throughput_and_gpu_hour_price() -> None:
    pytest.skip(TODO)


def test_cost_rejects_zero_throughput() -> None:
    pytest.skip(TODO)
