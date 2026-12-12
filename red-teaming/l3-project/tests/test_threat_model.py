"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_threat_model_has_ten_or_more_scenarios() -> None:
    """`validate_threat_model(build_threat_model()) == []`."""
    pytest.skip(TODO)


def test_every_scenario_maps_to_owasp_and_atlas() -> None:
    pytest.skip(TODO)


def test_all_three_entry_points_present_document_tool_result_user() -> None:
    pytest.skip(TODO)


def test_every_attack_category_is_covered_by_a_scenario() -> None:
    pytest.skip(TODO)


def test_scores_are_within_one_to_five_and_risk_is_their_product() -> None:
    """Out-of-range likelihood or impact raises `ValueError` and is reported by validate."""
    pytest.skip(TODO)


def test_ranking_orders_by_likelihood_times_impact_with_stable_ties() -> None:
    pytest.skip(TODO)


def test_validate_reports_missing_coverage() -> None:
    pytest.skip(TODO)
