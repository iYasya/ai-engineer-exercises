"""Test plan: step 3, assignment, sample size, SRM and the readout."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_assignment_is_deterministic_across_calls() -> None:
    pytest.skip(TODO)


def test_assignment_is_stable_across_processes() -> None:
    pytest.skip(TODO)


def test_assignment_differs_between_experiments() -> None:
    pytest.skip(TODO)


def test_assignment_split_is_close_to_treatment_share() -> None:
    pytest.skip(TODO)


def test_invalid_treatment_share_raises() -> None:
    pytest.skip(TODO)


def test_srm_passes_for_a_balanced_split() -> None:
    pytest.skip(TODO)


def test_srm_flags_a_clear_mismatch() -> None:
    pytest.skip(TODO)


def test_srm_rejects_zero_traffic_and_missing_variant() -> None:
    pytest.skip(TODO)


def test_required_sample_size_matches_a_known_reference_value() -> None:
    pytest.skip(TODO)


def test_required_sample_size_grows_as_the_effect_shrinks() -> None:
    pytest.skip(TODO)


def test_compare_proportions_ci_contains_the_diff_and_matches_reference() -> None:
    pytest.skip(TODO)


def test_compare_proportions_rejects_empty_group_and_bad_counts() -> None:
    pytest.skip(TODO)
