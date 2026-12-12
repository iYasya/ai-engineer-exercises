"""Test plan: batch scoring and serving. Replace each `pytest.skip`.

Endpoint tests drive `create_app` with `httpx2.AsyncClient(transport=httpx2.ASGITransport(app=app),
base_url="http://test")` in an `@pytest.mark.anyio` test (the anyio plugin ships with httpx2's
dependencies). Starlette's `TestClient` needs the `httpx` package, which is not installed here."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_batch_score_writes_predictions_with_model_version() -> None:
    pytest.skip(TODO)


def test_rerun_for_same_date_creates_no_duplicate_rows() -> None:
    pytest.skip(TODO)


def test_rerun_after_new_champion_updates_version_not_row_count() -> None:
    pytest.skip(TODO)


def test_missing_alias_raises_lookup_error() -> None:
    pytest.skip(TODO)


def test_empty_input_writes_nothing() -> None:
    pytest.skip(TODO)


def test_online_and_batch_predictions_match_for_100_rows() -> None:
    pytest.skip(TODO)


def test_api_rejects_invalid_row_with_422() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_postgres_upsert_is_idempotent() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_docker_image_scores_a_date_end_to_end() -> None:
    pytest.skip(TODO)
