"""Test plan: Retrieval modes. Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_vector_retriever_returns_top_k_chunks() -> None:
    pytest.skip(TODO)


def test_local_retriever_finds_entities_by_name_or_alias() -> None:
    pytest.skip(TODO)


def test_local_retriever_respects_hop_limit() -> None:
    pytest.skip(TODO)


def test_local_retriever_with_no_match_gives_empty_context() -> None:
    pytest.skip(TODO)


def test_global_retriever_maps_over_community_summaries() -> None:
    pytest.skip(TODO)


def test_hybrid_follows_seed_chunks_to_entities_to_graph() -> None:
    pytest.skip(TODO)


def test_all_modes_answer_through_one_interface() -> None:
    pytest.skip(TODO)


def test_unknown_mode_raises_key_error() -> None:
    pytest.skip(TODO)


def test_answer_usage_includes_retrieval_and_generation() -> None:
    pytest.skip(TODO)


def test_multi_hop_question_needs_graph_context_that_vector_misses() -> None:
    pytest.skip(TODO)
