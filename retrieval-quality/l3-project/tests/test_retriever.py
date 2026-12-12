"""Test plan: strategies behind one interface (criterion 1); fakes only."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_semantic_strategy_uses_only_dense_branch() -> None:
    pytest.skip(TODO)


def test_keyword_strategy_finds_exact_error_code() -> None:
    pytest.skip(TODO)


def test_hybrid_fuses_both_branches_with_rrf() -> None:
    pytest.skip(TODO)


def test_hybrid_rerank_reorders_candidates_by_reranker() -> None:
    pytest.skip(TODO)


def test_strategy_is_switched_by_config_alone() -> None:
    pytest.skip(TODO)


def test_top_k_limits_results_and_no_duplicate_chunk_ids() -> None:
    pytest.skip(TODO)


def test_debug_mode_returns_scores_of_every_stage() -> None:
    pytest.skip(TODO)


def test_non_debug_mode_leaves_stages_empty() -> None:
    pytest.skip(TODO)


def test_missing_reranker_for_rerank_strategy_raises() -> None:
    pytest.skip(TODO)
