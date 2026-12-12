"""Test plan: criterion 3, judgment list and nDCG@10."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_esci_labels_map_to_grades_3_2_1_0() -> None:
    """E -> 3, S -> 2, C -> 1, I -> 0; any other label raises ValueError."""
    pytest.skip(TODO)


def test_ndcg_is_one_for_ideal_ranking() -> None:
    pytest.skip(TODO)


def test_ndcg_is_lower_for_swapped_ranking_with_known_value() -> None:
    pytest.skip(TODO)


def test_ndcg_is_zero_when_no_relevant_documents() -> None:
    pytest.skip(TODO)


def test_ndcg_only_counts_top_k() -> None:
    pytest.skip(TODO)


def test_duplicate_ids_count_once() -> None:
    pytest.skip(TODO)


def test_load_judgments_rejects_grade_outside_0_3_with_line_number() -> None:
    pytest.skip(TODO)


def test_judgment_file_has_at_least_50_queries() -> None:
    """Reads data/judgments.jsonl once you have written it."""
    pytest.skip(TODO)


def test_every_judged_product_is_in_the_catalogue() -> None:
    """Every product id in data/judgments.jsonl exists in the ~2,000 product catalogue."""
    pytest.skip(TODO)


def test_evaluate_averages_per_query_scores() -> None:
    pytest.skip(TODO)


def test_change_table_shows_delta_against_previous_row() -> None:
    pytest.skip(TODO)
