"""Criterion 1: text (uk/en) and photo queries over a 10k+ catalogue in pgvector, p95 measured."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_rrf_fuse_scores_by_rank_not_by_raw_score() -> None:
    pytest.skip(TODO)


def test_rrf_fuse_breaks_ties_by_product_id_and_limits_top() -> None:
    pytest.skip(TODO)


def test_rrf_fuse_rejects_non_positive_k_and_handles_empty_input() -> None:
    pytest.skip(TODO)


def test_search_text_rejects_blank_query() -> None:
    pytest.skip(TODO)


def test_search_text_caption_config_without_caption_embedder_raises() -> None:
    pytest.skip(TODO)


def test_search_text_single_modality_returns_store_order() -> None:
    pytest.skip(TODO)


def test_search_text_with_two_modalities_fuses_rankings() -> None:
    pytest.skip(TODO)


def test_search_image_returns_the_same_product_for_its_own_photo() -> None:
    pytest.skip(TODO)


def test_ukrainian_and_english_queries_both_return_hits() -> None:
    """Use a hand-built aligned fake; `HashingEmbedder` text and image spaces are unrelated."""
    pytest.skip(TODO)


@pytest.mark.integration
def test_in_memory_and_pgvector_stores_give_the_same_ranking() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_pgvector_search_over_10k_products_reports_p95_latency() -> None:
    """p95 over 100 queries (text en/uk and photo) on the 10k ABO index."""
    pytest.skip(TODO)


@pytest.mark.integration
def test_pgvector_schema_creation_is_idempotent() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_open_clip_embedder_returns_normalised_vectors_of_model_dim() -> None:
    """The multilingual SigLIP 2 model from `config.Settings`."""
    pytest.skip(TODO)


@pytest.mark.heavy
def test_multilingual_caption_embedder_matches_ukrainian_query_to_english_caption() -> None:
    pytest.skip(TODO)
