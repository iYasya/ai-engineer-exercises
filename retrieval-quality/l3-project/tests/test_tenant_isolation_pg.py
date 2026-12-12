"""Integration: the same isolation guarantees against real PostgreSQL."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.integration
def test_pg_store_never_leaks_across_tenants_dense_and_keyword() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_pg_filters_are_in_the_sql_not_post_filtered() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_pg_keyword_search_uses_websearch_to_tsquery_and_gin_index() -> None:
    pytest.skip(TODO)
