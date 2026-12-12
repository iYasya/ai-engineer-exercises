"""Test plan: criterion 1, preprocessing and model are one Pipeline artifact."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_preprocessor_handles_numeric_categorical_and_high_cardinality_branches() -> None:
    """The high-cardinality branch is a `TargetEncoder`."""
    pytest.skip(TODO)


def test_unseen_category_at_inference_does_not_raise() -> None:
    pytest.skip(TODO)


def test_missing_values_in_every_branch_are_imputed() -> None:
    pytest.skip(TODO)


def test_feature_names_out_are_available_for_every_branch() -> None:
    pytest.skip(TODO)


def test_id_like_columns_are_handled_explicitly_not_silently_dropped() -> None:
    pytest.skip(TODO)


def test_model_pipeline_predicts_proba_on_raw_dataframe_rows() -> None:
    pytest.skip(TODO)


def test_baseline_pipeline_predicts_proba_on_raw_dataframe_rows() -> None:
    pytest.skip(TODO)


def test_gradient_boosting_uses_early_stopping() -> None:
    pytest.skip(TODO)


def test_saved_artifact_roundtrips_with_identical_predictions() -> None:
    pytest.skip(TODO)


def test_save_artifact_refuses_an_unfitted_pipeline() -> None:
    pytest.skip(TODO)


def test_load_artifact_missing_file_raises() -> None:
    pytest.skip(TODO)


def test_artifact_is_a_single_file_containing_preprocessing_and_model() -> None:
    pytest.skip(TODO)


def test_load_dataset_rejects_missing_columns_and_keeps_nans() -> None:
    pytest.skip(TODO)
