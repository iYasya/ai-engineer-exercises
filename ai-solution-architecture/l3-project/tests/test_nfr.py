"""Test plan: NFR evaluation. Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_nfr_set_covers_the_six_scenario_kinds_with_a_verification_each() -> None:
    """Your list: p95 latency, availability, peak throughput, residency, RTO/RPO and the monthly
    cost ceiling (6+ NFRs), each with a non-empty `verification`."""
    pytest.skip(TODO)


def test_at_most_passes_below_and_on_the_boundary() -> None:
    pytest.skip(TODO)


def test_at_most_fails_above_threshold() -> None:
    pytest.skip(TODO)


def test_at_least_passes_on_the_boundary_and_fails_below() -> None:
    """Availability and throughput are AT_LEAST."""
    pytest.skip(TODO)


def test_unmeasured_nfr_is_not_a_pass() -> None:
    pytest.skip(TODO)


def test_empty_verification_method_is_rejected() -> None:
    pytest.skip(TODO)


def test_negative_threshold_is_rejected() -> None:
    pytest.skip(TODO)


def test_evaluate_all_keeps_order_and_reports_missing_metrics() -> None:
    pytest.skip(TODO)


def test_duplicate_nfr_ids_are_rejected() -> None:
    pytest.skip(TODO)


def test_project_nfr_set_covers_latency_availability_throughput_residency_rto_rpo_cost() -> None:
    """Build your real NFR list and assert each has a verification method."""
    pytest.skip(TODO)
