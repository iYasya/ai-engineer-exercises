"""Test plan for `poc_scoping.prioritisation`. Every test is skipped until you write it."""

from __future__ import annotations

import pytest


def test_ranks_by_weighted_score_descending() -> None:
    """Value and feasibility raise the score, risk lowers it."""
    pytest.skip("TODO")


def test_ties_share_a_rank_and_keep_input_order() -> None:
    pytest.skip("TODO")


def test_fewer_than_five_use_cases_raises() -> None:
    pytest.skip("TODO")


def test_duplicate_names_raise() -> None:
    pytest.skip("TODO")


def test_all_zero_weights_raise() -> None:
    pytest.skip("TODO")


def test_place_on_matrix_assigns_quadrants_with_inclusive_cuts() -> None:
    """A use case exactly on both cuts is a quick win."""
    pytest.skip("TODO")
