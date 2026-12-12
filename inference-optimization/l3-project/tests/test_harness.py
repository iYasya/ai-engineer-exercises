"""Test plan: the harness against `FakeEngine`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_run_is_reproducible_for_a_seed() -> None:
    """Two runs, each on a fresh engine from `engine_factory`."""
    pytest.skip(TODO)


def test_one_result_per_request_ordered_by_id() -> None:
    pytest.skip(TODO)


def test_failed_request_is_kept_with_its_error() -> None:
    pytest.skip(TODO)


def test_higher_request_rate_raises_ttft_once_the_engine_saturates() -> None:
    """The latency-versus-throughput curve bends up at saturation."""
    pytest.skip(TODO)


def test_prefix_caching_lowers_ttft_for_shared_prefix_requests() -> None:
    pytest.skip(TODO)


def test_each_optimization_is_measured_separately_against_the_baseline() -> None:
    """`run_sweep`: baseline plus at least three configs, each differing from the baseline in one
    setting; `client_for` is called once per config."""
    pytest.skip(TODO)


def test_run_sweep_rejects_fewer_than_three_or_multi_flag_optimizations() -> None:
    pytest.skip(TODO)


def test_summarize_fills_goodput_and_cost_for_every_config() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_live_vllm_stream_records_every_token_time() -> None:
    pytest.skip("needs a running vLLM server")
