"""Test plan: confidence intervals, paired tests, agreement. Each test is skipped until written."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_bootstrap_ci_contains_estimate_and_is_seeded() -> None:
    pytest.skip(TODO)


def test_bootstrap_ci_narrows_with_more_cases() -> None:
    pytest.skip(TODO)


def test_bootstrap_ci_of_constant_scores_has_zero_width() -> None:
    pytest.skip(TODO)


def test_bootstrap_ci_rejects_empty_input_and_bad_confidence() -> None:
    pytest.skip(TODO)


def test_paired_bootstrap_detects_a_clear_improvement() -> None:
    pytest.skip(TODO)


def test_paired_bootstrap_is_not_significant_for_identical_runs() -> None:
    pytest.skip(TODO)


def test_paired_bootstrap_rejects_misaligned_inputs() -> None:
    pytest.skip(TODO)


def test_mcnemar_counts_only_discordant_cases() -> None:
    pytest.skip(TODO)


def test_mcnemar_without_discordant_cases_is_one() -> None:
    pytest.skip(TODO)


def test_kappa_is_one_for_perfect_agreement() -> None:
    pytest.skip(TODO)


def test_kappa_is_near_zero_for_chance_agreement() -> None:
    pytest.skip(TODO)


def test_kappa_handles_single_label_edge_case() -> None:
    pytest.skip(TODO)


def test_required_sample_size_for_5_percent_margin() -> None:
    pytest.skip(TODO)
