"""Test plan for `poc_scoping.estimation`. Every test is skipped until you write it."""

from __future__ import annotations

import pytest


def test_pert_mean_and_stdev_of_one_task() -> None:
    """(o + 4m + p) / 6 and (p - o) / 6."""
    pytest.skip("TODO")


def test_unordered_three_points_raise() -> None:
    pytest.skip("TODO")


def test_aggregate_sums_means_and_combines_variances() -> None:
    pytest.skip("TODO")


def test_aggregate_low_is_clamped_at_zero() -> None:
    pytest.skip("TODO")


def test_aggregate_rejects_empty_list_and_negative_z() -> None:
    pytest.skip("TODO")


def test_poc_and_production_ranges_are_both_reported() -> None:
    """Estimate both phases with `z=2` (E ± 2σ); production range is wider."""
    pytest.skip("TODO")
