"""The benchmark end to end on a real database. Slow: 100k+ vectors."""

from __future__ import annotations

import pytest

TODO = "not written yet"

pytestmark = pytest.mark.integration


def test_run_benchmark_reports_three_configs_on_100k_vectors(dsn: str) -> None:
    pytest.skip(TODO)


def test_higher_ef_search_does_not_lower_recall(dsn: str) -> None:
    pytest.skip(TODO)


def test_each_result_has_recall_in_unit_interval_and_positive_p95(dsn: str) -> None:
    pytest.skip(TODO)
