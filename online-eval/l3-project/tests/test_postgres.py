"""Integration test plan: the same `TraceStore` contract against a real PostgreSQL.
Deselected by default; run with `DATABASE_URL=... uv run pytest -m integration`."""

from __future__ import annotations

import pytest

TODO = "not written yet"
pytestmark = pytest.mark.integration


def test_schema_creation_is_idempotent() -> None:
    pytest.skip(TODO)


def test_store_contract_matches_the_in_memory_fake() -> None:
    pytest.skip(TODO)


def test_feedback_requires_an_existing_trace_foreign_key() -> None:
    pytest.skip(TODO)


def test_review_queue_unique_per_trace_and_day() -> None:
    pytest.skip(TODO)


def test_daily_negative_share_per_prompt_version() -> None:
    pytest.skip(TODO)


def test_answers_without_feedback_stay_in_the_denominator() -> None:
    pytest.skip(TODO)
