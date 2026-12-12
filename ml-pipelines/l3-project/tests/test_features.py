"""Test plan: training and serving preprocessing parity. Replace each `pytest.skip`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_training_and_serving_preprocessing_give_identical_features() -> None:
    pytest.skip(TODO)


def test_training_batch_job_and_api_give_identical_features_and_predictions_for_100_rows() -> None:
    """The same 100 rows through `fit_feature_params`/`build_matrix` (training), `batch_score` and
    the `create_app` endpoint (an `httpx2.AsyncClient` over `httpx2.ASGITransport`, in an
    `@pytest.mark.anyio` test, as described in `test_scoring.py`): equal feature matrices and
    equal predictions."""
    pytest.skip(TODO)


def test_build_features_is_deterministic_and_pure() -> None:
    pytest.skip(TODO)


def test_feature_vector_length_matches_feature_names() -> None:
    pytest.skip(TODO)


def test_missing_field_raises_value_error_naming_it() -> None:
    pytest.skip(TODO)


def test_fitted_parameters_come_from_training_not_recomputed() -> None:
    pytest.skip(TODO)
