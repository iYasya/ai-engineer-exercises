"""Test plan: each test is skipped until you write it."""

import pytest


def test_each_nist_function_has_two_actions() -> None:
    """Govern, Map, Measure, Manage each need at least two."""
    pytest.skip("TODO")


def test_action_points_to_existing_policy_section() -> None:
    """Unknown policy_section is reported."""
    pytest.skip("TODO")


def test_unmapped_policy_section_reported() -> None:
    """Every policy section is covered by an action."""
    pytest.skip("TODO")


def test_genai_risk_named_on_actions() -> None:
    """Hint: warn when no action cites a Generative AI Profile risk."""
    pytest.skip("TODO")


def test_iso_gap_list_not_empty_and_explained() -> None:
    """Every gap has gap text unless the requirement is met."""
    pytest.skip("TODO")


def test_iso_gaps_cover_clauses_4_to_10() -> None:
    """A gap list missing any clause from 4 to 10 is reported by check_pack."""
    pytest.skip("TODO")
