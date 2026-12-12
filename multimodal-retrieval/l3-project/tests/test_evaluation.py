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


def test_choose_config_picks_highest_recall_deterministically() -> None:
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
def test_vlm_captions_for_eval_subset_cost_and_quality() -> None:
    pytest.skip(TODO)
