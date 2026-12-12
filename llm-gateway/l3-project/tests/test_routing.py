"""Test plan: routing, fallback and cooldown. Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_simple_shuffle_distributes_by_weight_with_seeded_rng() -> None:
    pytest.skip(TODO)


def test_latency_based_routing_prefers_the_faster_deployment() -> None:
    pytest.skip(TODO)


def test_deployment_enters_cooldown_after_allowed_fails() -> None:
    pytest.skip(TODO)


def test_failures_outside_the_window_do_not_trigger_cooldown() -> None:
    pytest.skip(TODO)


def test_deployment_returns_after_cooldown_and_probe_success_clears_failures() -> None:
    pytest.skip(TODO)


def test_failed_probe_after_cooldown_cools_down_again() -> None:
    pytest.skip(TODO)


def test_fault_injection_traffic_moves_to_healthy_deployment_and_returns() -> None:
    """Two deployments of one model (the real provider and a local mock you can stop): stop one
    with `FaultyUpstream`, traffic moves to the other, and returns after cooldown."""
    pytest.skip(TODO)


def test_all_deployments_down_raises_no_healthy_deployment() -> None:
    pytest.skip(TODO)


def test_non_retryable_upstream_error_is_not_retried_and_does_not_count_toward_cooldown() -> None:
    pytest.skip(TODO)


def test_stream_failing_before_first_chunk_fails_over() -> None:
    pytest.skip(TODO)


def test_stream_broken_midway_is_settled_with_delivered_tokens_and_not_restarted() -> None:
    pytest.skip(TODO)
