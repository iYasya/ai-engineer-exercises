"""Pure functions of the benchmark; the database run itself is in test_bench_integration."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_recall_is_one_for_identical_rankings() -> None:
    pytest.skip(TODO)


def test_recall_ignores_order_inside_top_k() -> None:
    pytest.skip(TODO)


def test_recall_is_mean_over_queries() -> None:
    pytest.skip(TODO)


def test_recall_rejects_mismatched_lengths_and_empty_input() -> None:
    pytest.skip(TODO)


def test_p95_nearest_rank_on_known_values() -> None:
    pytest.skip(TODO)


def test_p95_rejects_empty_input() -> None:
    pytest.skip(TODO)


def test_default_configs_has_at_least_three_distinct_names() -> None:
    pytest.skip(TODO)


def test_render_report_lists_every_config_sorted_by_recall() -> None:
    pytest.skip(TODO)


def test_report_has_config_recall_and_p95_columns() -> None:
    """Header `config | recall@10 against exact search | p95 latency, ms`."""
    pytest.skip(TODO)


def test_assign_tenants_is_skewed_99_to_1_and_seeded() -> None:
    pytest.skip(TODO)
