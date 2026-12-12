"""Test plan: Neo4j (integration). Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

pytestmark = pytest.mark.integration

TODO = "not written yet"


def test_cypher_neighbours_path_and_aggregation_on_the_hand_built_graph() -> None:
    pytest.skip(TODO)


def test_upsert_entity_twice_creates_one_node() -> None:
    pytest.skip(TODO)


def test_neo4j_store_matches_in_memory_store_behaviour() -> None:
    pytest.skip(TODO)
