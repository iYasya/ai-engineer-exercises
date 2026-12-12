"""Test plan: criterion 3, comparison with logistic regression and bootstrap intervals."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_bootstrap_interval_contains_point_estimate() -> None:
    pytest.skip(TODO)


def test_bootstrap_interval_is_deterministic_for_a_seed() -> None:
    pytest.skip(TODO)


def test_bootstrap_interval_narrows_with_more_samples() -> None:
    pytest.skip(TODO)


def test_bootstrap_skips_single_class_resamples() -> None:
    pytest.skip(TODO)


def test_bootstrap_rejects_empty_mismatched_or_bad_confidence() -> None:
    pytest.skip(TODO)


def test_compare_models_uses_the_same_resamples_for_both_models() -> None:
    pytest.skip(TODO)


def test_compare_models_identical_scores_give_difference_interval_around_zero() -> None:
    pytest.skip(TODO)


def test_challenger_is_better_only_when_difference_interval_is_above_zero() -> None:
    pytest.skip(TODO)


def test_boosted_model_vs_logistic_regression_on_holdout_period() -> None:
    """1,000 resamples at 95% on the held-out period: ROC AUC with an interval for each model and
    an interval for their difference."""
    pytest.skip(TODO)
