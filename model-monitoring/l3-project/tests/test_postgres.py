"""Integration test plan: needs PostgreSQL (`docker compose up -d`, then
`uv run pytest -m integration`). Deselected by default."""

from __future__ import annotations

import pytest

TODO = "not written yet"
pytestmark = pytest.mark.integration


def test_schema_applies_and_predictions_roundtrip_jsonb() -> None:
    pytest.skip(TODO)


def test_weekly_precision_recall_sql_per_model_version() -> None:
    pytest.skip(TODO)


def test_save_drift_upsert_is_idempotent() -> None:
    pytest.skip(TODO)
