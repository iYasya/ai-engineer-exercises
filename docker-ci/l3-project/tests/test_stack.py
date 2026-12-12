"""Integration test plan: needs the Docker Compose stack. Deselected by default;
run with `uv run pytest -m integration` after `docker compose up -d`."""

from __future__ import annotations

import pytest

from tests.conftest import TODO

pytestmark = pytest.mark.integration


def test_stack_comes_up_healthy_from_a_clean_environment() -> None:
    pytest.skip(TODO)


def test_ready_reports_down_when_postgres_or_redis_is_stopped() -> None:
    pytest.skip(TODO)


def test_uploaded_document_is_indexed_by_the_worker_end_to_end() -> None:
    pytest.skip(TODO)


def test_ingestion_resumes_after_llm_outage_ends() -> None:
    pytest.skip(TODO)


def test_worker_exits_cleanly_on_sigterm() -> None:
    pytest.skip(TODO)


def test_ollama_embedder_returns_one_vector_per_text() -> None:
    """Needs the `ollama` service with `nomic-embed-text` pulled."""
    pytest.skip(TODO)
