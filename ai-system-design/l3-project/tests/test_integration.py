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
