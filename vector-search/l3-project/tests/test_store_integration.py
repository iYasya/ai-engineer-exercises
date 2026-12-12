"""`PgVectorStore` on a real PostgreSQL with pgvector. Tenant isolation is the key property."""

from __future__ import annotations

import pytest

TODO = "not written yet"

pytestmark = pytest.mark.integration


def test_tenant_never_sees_vectors_of_another_tenant(dsn: str) -> None:
    pytest.skip(TODO)


def test_isolation_holds_when_query_is_identical_to_other_tenants_vector(dsn: str) -> None:
    """Insert tenant B's vector equal to the query; tenant A must still not get it."""
    pytest.skip(TODO)


def test_isolation_holds_with_doc_type_filter_and_iterative_scan_off_and_on(dsn: str) -> None:
    pytest.skip(TODO)


def test_selective_tenant_returns_exactly_k_with_hnsw_index(dsn: str) -> None:
    """The 1% tenant among the 99% one on the dbpedia rows, HNSW present: still k rows."""
    pytest.skip(TODO)


def test_results_match_exact_search_on_small_dataset(dsn: str) -> None:
    pytest.skip(TODO)


def test_add_rejects_wrong_dimension(dsn: str) -> None:
    pytest.skip(TODO)
