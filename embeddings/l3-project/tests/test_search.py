"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_semantic_search_finds_paraphrase_of_a_document() -> None:
    pytest.skip(TODO)


def test_query_embedder_with_other_model_is_rejected() -> None:
    pytest.skip(TODO)


def test_query_embedder_with_other_dimensions_is_rejected() -> None:
    pytest.skip(TODO)


def test_bm25_finds_exact_code_through_same_interface() -> None:
    pytest.skip(TODO)


def test_both_searchers_return_ranked_hits_with_ranks_from_one() -> None:
    pytest.skip(TODO)
