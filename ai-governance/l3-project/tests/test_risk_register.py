"""Test plan: each test is skipped until you write it."""

import pytest


def test_ten_risks_per_solution_threshold() -> None:
    """A solution below the documented minimum is reported."""
    pytest.skip("TODO")


def test_risk_without_owner_or_controls_reported() -> None:
    """Owner and at least one control are required."""
    pytest.skip("TODO")


def test_technical_control_without_evidence_reported() -> None:
    """Each technical control links to an eval report, test or log, or is marked no_evidence."""
    pytest.skip("TODO")


def test_evidence_path_must_exist_under_root() -> None:
    """With evidence_root, a missing file is reported; without it nothing is read."""
    pytest.skip("TODO")


def test_residual_score_is_monotonic() -> None:
    """Raising likelihood or impact never lowers the score."""
    pytest.skip("TODO")


def test_residual_above_inherent_reported() -> None:
    """Residual risk higher than inherent is an error."""
    pytest.skip("TODO")


def test_review_date_checked_without_reading_clock() -> None:
    """Stale review dates are found relative to a parameter, not the wall clock."""
    pytest.skip("TODO")


def test_valid_register_has_no_findings() -> None:
    """make_risks() with evidence_root passes."""
    pytest.skip("TODO")
