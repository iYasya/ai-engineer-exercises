"""The benchmark end to end on a real database. Slow: 100k+ vectors."""

from __future__ import annotations

import pytest

TODO = "not written yet"

pytestmark = pytest.mark.integration


def test_run_benchmark_reports_three_configs_on_100k_vectors(dsn: str) -> None:
    """Runs on the dbpedia parquet (1536-dim, 200 query rows, each excluded from its own
    result), not on random vectors."""
    pytest.skip(TODO)


def test_highest_ef_search_recall_is_not_below_lowest_minus_001(dsn: str) -> None:
    """HNSW recall need not be monotone in `ef_search` on a finite query set, so compare only the
    two ends: recall at the highest value >= recall at the lowest - 0.01."""
    pytest.skip(TODO)


def test_query_vector_is_not_its_own_nearest_neighbour(dsn: str) -> None:
    """A query row is excluded from its own exact and approximate result lists."""
    pytest.skip(TODO)


def test_each_result_has_recall_in_unit_interval_and_positive_p95(dsn: str) -> None:
    pytest.skip(TODO)
