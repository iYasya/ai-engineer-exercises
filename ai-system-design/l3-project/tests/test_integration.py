"""Test plan: real Redis and PostgreSQL (marker `integration`, deselected by default)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.integration
def test_redis_queue_survives_worker_kill() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_pgvector_store_filters_by_tenant() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_ollama_embedder_returns_one_768_dim_vector_per_text() -> None:
    """Needs a local Ollama with `nomic-embed-text` pulled."""
    pytest.skip(TODO)


def test_ollama_embedder_raises_on_unreachable_server_or_wrong_vector_count() -> None:
    """Offline: use `httpx2.MockTransport` for the client; no network."""
    pytest.skip(TODO)
