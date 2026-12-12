"""Test plan: criterion 2, CV strategy (groups/time) and the held-out period."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_split_by_period_holds_out_the_last_n_periods() -> None:
    pytest.skip(TODO)


def test_split_by_period_has_no_period_overlap_and_all_holdout_is_later() -> None:
    pytest.skip(TODO)


def test_split_by_period_rejects_zero_or_all_periods() -> None:
    pytest.skip(TODO)


def test_split_by_period_does_not_modify_input() -> None:
    pytest.skip(TODO)


def test_group_folds_never_share_a_customer_between_train_and_validation() -> None:
    pytest.skip(TODO)


def test_group_folds_cover_every_row_exactly_once_in_validation() -> None:
    pytest.skip(TODO)


def test_naive_folds_do_leak_customers_on_the_synthetic_data() -> None:
    pytest.skip(TODO)


def test_naive_cv_score_is_more_optimistic_than_group_cv_score() -> None:
    pytest.skip(TODO)


def test_cross_validate_fits_preprocessing_inside_each_fold() -> None:
    pytest.skip(TODO)


def test_cross_validate_does_not_modify_the_given_pipeline() -> None:
    pytest.skip(TODO)


def test_cross_validate_returns_one_score_per_fold() -> None:
    pytest.skip(TODO)


def test_cv_table_has_kfold_groupkfold_and_holdout_rows() -> None:
    """Three rows (KFold, GroupKFold, held-out periods) with a ROC AUC each; the KFold row is
    above the GroupKFold row on the synthetic data (the sentence for the README)."""
    pytest.skip(TODO)


def test_cv_score_and_holdout_score_are_both_reported() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_full_pipeline_on_a_real_dataset_from_data_dir() -> None:
    """Needs the real dataset you downloaded into `data/`: run with `pytest -m live`."""
    pytest.skip(TODO)
