"""Endpoint behaviour with `InMemoryVectorStore`.

Drive the app with `httpx2.AsyncClient(transport=httpx2.ASGITransport(app=create_app(store)),
base_url="http://test")` in `@pytest.mark.anyio` tests (anyio ships with Starlette). FastAPI's
`TestClient` needs `httpx`, which is not installed.
"""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_search_returns_exactly_k_hits_when_enough_data() -> None:
    pytest.skip(TODO)


def test_small_tenant_still_gets_exactly_k_hits() -> None:
    """The `tiny` tenant (12 chunks next to 65 others) returns 10 for k=10, like the 1% tenant."""
    pytest.skip(TODO)


def test_search_returns_fewer_only_when_slice_is_smaller_than_k() -> None:
    """acme/manual has 5 chunks, so k=10 with doc_types=['manual'] gives 5."""
    pytest.skip(TODO)


def test_doc_type_filter_limits_results() -> None:
    pytest.skip(TODO)


def test_hits_are_sorted_by_ascending_distance() -> None:
    pytest.skip(TODO)


def test_unknown_tenant_returns_empty_list() -> None:
    pytest.skip(TODO)


def test_wrong_vector_dimension_is_422() -> None:
    pytest.skip(TODO)


def test_empty_doc_types_list_and_k_out_of_range_are_422() -> None:
    pytest.skip(TODO)


def test_missing_tenant_id_is_422() -> None:
    pytest.skip(TODO)


def test_response_never_contains_other_tenants_chunks() -> None:
    pytest.skip(TODO)
