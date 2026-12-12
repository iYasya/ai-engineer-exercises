"""`GraphStore` on Neo4j. Needs the `neo4j` extra and `docker compose up -d`."""

from __future__ import annotations

from collections.abc import Sequence

from graphrag_lab.models import Community, Entity, Relation


class Neo4jGraphStore:
    """Same contract as `protocols.GraphStore`; the in-memory fake is the behavioural reference.

    Hints: `MERGE` on `Entity.id`, keep `doc_ids` as a list property on nodes and edges, relation
    types come from the fixed schema (Cypher cannot parameterise them, so validate before building
    the query string: never interpolate model output).
    """

    def __init__(self, uri: str, user: str, password: str) -> None:
        raise NotImplementedError

    def upsert_entity(self, entity: Entity, doc_id: str) -> None:
        raise NotImplementedError

    def upsert_relation(self, relation: Relation, doc_id: str) -> None:
        raise NotImplementedError

    def remove_document(self, doc_id: str) -> None:
        raise NotImplementedError

    def merge_entities(self, keep_id: str, drop_id: str) -> None:
        raise NotImplementedError

    def entities(self) -> list[Entity]:
        raise NotImplementedError

    def relations(self) -> list[Relation]:
        raise NotImplementedError

    def mentions(self, doc_id: str) -> list[str]:
        raise NotImplementedError

    def neighbourhood(self, entity_ids: Sequence[str], hops: int) -> list[Relation]:
        raise NotImplementedError

    def set_communities(self, communities: Sequence[Community]) -> None:
        raise NotImplementedError

    def communities(self) -> list[Community]:
        raise NotImplementedError
