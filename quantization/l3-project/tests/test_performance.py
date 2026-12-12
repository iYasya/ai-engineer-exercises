"""Test plan: the performance table (memory, concurrency, throughput, p50 latency)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_parse_startup_log_reads_weights_kv_cache_and_concurrency() -> None:
    """Feed a log excerpt copied from the vLLM version you run."""
    pytest.skip(TODO)


def test_parse_startup_log_names_the_missing_field() -> None:
    pytest.skip(TODO)


def test_percentile_interpolates_and_rejects_bad_input() -> None:
    pytest.skip(TODO)


def test_summarize_computes_throughput_and_p50() -> None:
    pytest.skip(TODO)


def test_measure_all_uses_the_same_config_for_every_variant() -> None:
    pytest.skip(TODO)


def test_measure_all_load_tests_at_the_plan_concurrency() -> None:
    pytest.skip(TODO)


def test_measure_all_stops_the_server_when_a_run_fails() -> None:
    pytest.skip(TODO)


def test_int4_uses_less_memory_and_allows_more_concurrency_than_bf16() -> None:
    """With the FakeBackend numbers; the point is the table ordering, not real hardware."""
    pytest.skip(TODO)
