"""Criterion 2: 100 labelled queries -> Recall@10 for images, captions and fusion; config chosen."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_recall_at_k_counts_relevant_found_in_top_k() -> None:
    pytest.skip(TODO)


def test_recall_at_k_empty_relevant_raises() -> None:
    pytest.skip(TODO)


def test_evaluate_configs_reports_mean_recall_per_config() -> None:
    pytest.skip(TODO)


def test_evaluate_configs_covers_text_and_photo_queries() -> None:
    pytest.skip(TODO)


def test_eval_report_splits_recall_by_query_kind() -> None:
    """Recall@10 per config for en, uk and photo queries separately; the results table has the
    columns configuration | Recall@10 en | Recall@10 uk | Recall@10 photo."""
    pytest.skip(TODO)


def test_pool_candidates_unions_top_20_of_every_config_for_text_queries() -> None:
    pytest.skip(TODO)


def test_query_kind_is_photo_for_image_queries_else_language() -> None:
    """`LabelledQuery.kind` is already implemented in models.py; cover its ValueError cases."""
    pytest.skip(TODO)


def test_choose_config_picks_highest_mean_recall_deterministically() -> None:
    pytest.skip(TODO)


def test_choose_config_empty_raises() -> None:
    pytest.skip(TODO)


def test_percentile_nearest_rank_and_invalid_inputs() -> None:
    pytest.skip(TODO)


def test_measure_latency_discards_warm_up_and_returns_one_value_per_run() -> None:
    pytest.skip(TODO)


def test_rrf_beats_raw_score_mixing_on_a_modality_gap_fixture() -> None:
    """Build two rankings whose raw scores live on different scales."""
    pytest.skip(TODO)


@pytest.mark.live
def test_haiku_batch_captions_for_eval_subset_cost_and_quality() -> None:
    """`claude-haiku-5-5` through Message Batches; results keyed by `custom_id`, token totals
    feed the cost report."""
    pytest.skip(TODO)
