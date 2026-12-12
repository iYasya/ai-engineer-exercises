"""Test plan: each test is skipped until you write it."""

import pytest


def test_exactly_one_riskiest_solution() -> None:
    """Zero or two riskiest solutions is an error."""
    pytest.skip("TODO")


def test_riskiest_matches_highest_residual_risk() -> None:
    """The flagged solution has the highest residual score."""
    pytest.skip("TODO")


def test_dangling_solution_references_reported() -> None:
    """Inventory or risk pointing at an unlisted solution."""
    pytest.skip("TODO")


def test_every_solution_has_an_inventory_entry() -> None:
    """A solution no inventory entry points to has no AI Act classification."""
    pytest.skip("TODO")


def test_three_solutions_required() -> None:
    """The pack covers exactly three solutions."""
    pytest.skip("TODO")


def test_valid_pack_has_no_findings() -> None:
    """make_pack() with evidence_root and an `as_of` before 2030-06-01 passes check_pack."""
    pytest.skip("TODO")
