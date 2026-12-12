"""Pipeline construction and tuning, including the no-test-set-leakage guards."""

from __future__ import annotations

import pytest

TODO = "TODO: write this test"


def test_build_pipeline_has_tfidf_then_logistic_regression_with_named_steps() -> None:
    pytest.skip(TODO)


def test_default_param_grid_tunes_alpha_and_the_ngram_range() -> None:
    pytest.skip(TODO)


def test_build_pipeline_passes_alpha_to_the_classifier() -> None:
    pytest.skip(TODO)


def test_pipeline_fit_predict_works_on_the_tiny_dataset() -> None:
    pytest.skip(TODO)


def test_build_baseline_rejects_an_unknown_strategy() -> None:
    pytest.skip(TODO)


def test_tune_pipeline_returns_best_params_from_the_grid_and_a_fitted_estimator() -> None:
    pytest.skip(TODO)


def test_tune_pipeline_cv_results_cover_every_grid_value() -> None:
    """Every (alpha, ngram_range) combination appears, each scored over 5 folds."""
    pytest.skip(TODO)


def test_tune_pipeline_is_reproducible_with_fixed_seeds() -> None:
    pytest.skip(TODO)


def test_tune_pipeline_raises_when_a_class_has_fewer_rows_than_cv_folds() -> None:
    pytest.skip(TODO)


def test_tuning_never_sees_test_texts() -> None:
    """LEAKAGE GUARD: wrap the pipeline's vectorizer (or the estimator's fit) in a spy that
    records every text it receives during `tune_pipeline`; assert no test text is among them.
    Note the signature takes only `train`, so also assert the vectorizer vocabulary of the
    tuned estimator contains words that occur only in test texts: none."""
    pytest.skip(TODO)


def test_changing_test_labels_does_not_change_tuning_result() -> None:
    """LEAKAGE GUARD: tune twice, once with the original test frame and once with its labels
    shuffled; best_params and cv scores must be identical because test never enters tuning."""
    pytest.skip(TODO)


def test_vectorizer_is_refit_per_cv_fold_not_once_on_all_train_text() -> None:
    """LEAKAGE GUARD: count `fit` calls of the vectorizer during tuning; must be at least
    cv folds per candidate, which fails if tf-idf was fitted outside the pipeline."""
    pytest.skip(TODO)
