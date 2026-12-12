"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.heavy
def test_cosine_matches_sentence_transformers_util_cos_sim() -> None:
    """Compare scores with `sentence_transformers.util.cos_sim` (needs the `local` extra)."""
    pytest.skip(TODO)


def test_cosine_does_not_assume_normalised_inputs() -> None:
    pytest.skip(TODO)


def test_zero_vector_scores_zero() -> None:
    pytest.skip(TODO)


def test_shape_mismatch_raises() -> None:
    pytest.skip(TODO)


def test_top_k_orders_best_first_and_breaks_ties_by_index() -> None:
    pytest.skip(TODO)


def test_top_k_larger_than_corpus_returns_all() -> None:
    pytest.skip(TODO)


def test_top_k_non_positive_raises() -> None:
    pytest.skip(TODO)
