"""Test plan: Entity resolution. Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_openai_variants_normalise_to_one_name() -> None:
    pytest.skip(TODO)


def test_same_name_different_type_never_merges() -> None:
    pytest.skip(TODO)


def test_embedding_similarity_above_threshold_merges() -> None:
    pytest.skip(TODO)


def test_embedding_similarity_below_threshold_does_not_merge() -> None:
    pytest.skip(TODO)


def test_chain_of_matches_collapses_onto_one_node() -> None:
    pytest.skip(TODO)


def test_merge_keeps_aliases_and_repoints_relations() -> None:
    pytest.skip(TODO)


def test_resolution_is_idempotent() -> None:
    pytest.skip(TODO)


def test_node_count_before_and_after_is_reported() -> None:
    pytest.skip(TODO)
