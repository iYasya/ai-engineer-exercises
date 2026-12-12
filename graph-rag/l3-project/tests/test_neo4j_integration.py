"""Test plan: Neo4j (integration). Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

pytestmark = pytest.mark.integration

TODO = "not written yet"


def test_neo4j_local_search_matches_in_memory_on_project_graph() -> None:
    """Index a small project-like graph into both stores; `LocalGraphRetriever` returns the same
    entities and relations within the hop limit."""
    pytest.skip(TODO)


def test_upsert_entity_twice_creates_one_node() -> None:
    pytest.skip(TODO)


def test_neo4j_store_matches_in_memory_store_behaviour() -> None:
    pytest.skip(TODO)
