"""Test plan: tenant context and isolation. Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_resolve_tenant_from_credential_builds_context_with_plan() -> None:
    pytest.skip(TODO)


def test_unknown_tenant_raises_unknown_tenant() -> None:
    pytest.skip(TODO)


def test_current_without_context_raises_lookup_error() -> None:
    pytest.skip(TODO)


def test_tenant_context_is_isolated_between_concurrent_requests() -> None:
    pytest.skip(TODO)


def test_vector_search_never_returns_another_tenants_chunks() -> None:
    pytest.skip(TODO)


def test_job_status_of_another_tenant_is_not_visible() -> None:
    pytest.skip(TODO)
