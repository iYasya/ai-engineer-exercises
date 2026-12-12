"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_index_command_prints_computed_and_reused_counts() -> None:
    pytest.skip(TODO)


def test_query_command_prints_ranked_hits() -> None:
    pytest.skip(TODO)


def test_query_with_mismatched_model_exits_with_code_2() -> None:
    pytest.skip(TODO)


def test_keyword_mode_needs_no_embedder() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_index_with_real_api_model_end_to_end() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_scores_match_sentence_transformers_cos_sim() -> None:
    """Needs the `local` extra: compare your NumPy cosine with `util.cos_sim`."""
    pytest.skip(TODO)
