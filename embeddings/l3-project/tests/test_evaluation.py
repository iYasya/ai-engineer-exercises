"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_hit_rate_at_k_counts_only_the_first_k() -> None:
    pytest.skip(TODO)


def test_reciprocal_rank_of_first_relevant_and_of_a_miss() -> None:
    pytest.skip(TODO)


def test_evaluate_averages_metrics_and_records_latency() -> None:
    pytest.skip(TODO)


def test_evaluate_rejects_empty_query_list() -> None:
    pytest.skip(TODO)


def test_winners_lists_queries_only_one_system_answers() -> None:
    pytest.skip(TODO)


def test_report_has_all_metrics_for_every_system_and_examples() -> None:
    pytest.skip(TODO)


def test_report_covers_bm25_openai_and_one_local_model() -> None:
    """Rows: BM25, `text-embedding-3-small`, one local model; columns system | hit rate@5 | MRR |
    p50 query latency | $ per 1M tokens."""
    pytest.skip(TODO)


def test_report_lists_at_least_three_wins_per_approach() -> None:
    """`winners` / `render_report`: at least 3 queries won by BM25 and 3 won by semantic search;
    fewer raises `ValueError`."""
    pytest.skip(TODO)


def test_query_set_has_30_plus_queries_half_paraphrases_half_exact_names() -> None:
    """Check your labelled queries file: `LabelledQuery.kind` split about 50/50."""
    pytest.skip(TODO)
