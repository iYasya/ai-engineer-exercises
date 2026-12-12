"""Test plan: real Redis and PostgreSQL (marker `integration`, deselected by default)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.integration
def test_redis_bucket_matches_in_memory_bucket_on_the_same_scenarios() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_lua_take_is_atomic_under_concurrent_clients() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_two_gateway_replicas_share_tpm_and_budget_through_redis() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_budget_and_audit_survive_a_replica_restart() -> None:
    pytest.skip(TODO)
