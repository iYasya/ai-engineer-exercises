"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_psi_zero_for_identical_samples() -> None:
    pytest.skip(TODO)


def test_psi_numeric_uses_reference_quantile_bins() -> None:
    pytest.skip(TODO)


def test_psi_out_of_range_values_land_in_end_bins() -> None:
    pytest.skip(TODO)


def test_psi_categorical_handles_unseen_category() -> None:
    pytest.skip(TODO)


def test_psi_grows_with_shift() -> None:
    pytest.skip(TODO)


def test_ks_pvalue_tiny_on_1m_rows_for_0_05_std_shift() -> None:
    pytest.skip(TODO)


def test_ks_pvalue_not_significant_on_1k_rows_for_same_shift() -> None:
    pytest.skip(TODO)


def test_compute_drift_covers_every_feature() -> None:
    pytest.skip(TODO)


def test_top_features_deterministic_on_ties() -> None:
    pytest.skip(TODO)
