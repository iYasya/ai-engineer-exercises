"""Ports. Neo4j, the vector DB and the LLM sit behind these so tests use the fakes."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol, TypeVar

from pydantic import BaseModel

from graphrag_lab.models import Community, Entity, Relation, Usage

T = TypeVar("T", bound=BaseModel)


class LLM(Protocol):
    def complete(self, system: str, prompt: str) -> tuple[str, Usage]: ...

    def extract(self, system: str, prompt: str, model: type[T]) -> tuple[T, Usage]:
        """Structured output validated against `model`."""
        ...


class Embedder(Protocol):
    def embed(self, texts: Sequence[str]) -> list[list[float]]: ...


class VectorStore(Protocol):
    def upsert(self, ids: Sequence[str], vectors: Sequence[Sequence[float]]) -> None: ...

    def delete(self, ids: Sequence[str]) -> None: ...

    def search(self, vector: Sequence[float], k: int) -> list[tuple[str, float]]:
        """(id, cosine similarity) best first."""
        ...


class GraphStore(Protocol):
    """A property graph with per-document provenance, so one document can be replaced alone.

    Every node and edge remembers the set of documents that asserted it. `remove_document`
    drops that document from every set and deletes whatever is left with no document.
    """

    def upsert_entity(self, entity: Entity, doc_id: str) -> None:
        """Idempotent (Cypher: `MERGE (e:Entity {id: $id})`); adds `doc_id` to provenance and
        unions `aliases` with the stored ones (a re-indexed document must not undo a merge)."""
        ...

    def upsert_relation(self, relation: Relation, doc_id: str) -> None: ...

    def remove_document(self, doc_id: str) -> None: ...

    def merge_entities(self, keep_id: str, drop_id: str) -> None:
        """Re-point edges and provenance of `drop_id` to `keep_id`, add its name as an alias."""
        ...

    def entities(self) -> list[Entity]: ...

    def relations(self) -> list[Relation]: ...

    def mentions(self, doc_id: str) -> list[str]:
        """Entity ids asserted by the document."""
        ...

    def neighbourhood(self, entity_ids: Sequence[str], hops: int) -> list[Relation]:
        """Relations reachable within `hops` (undirected) from the given entities."""
        ...

    def set_communities(self, communities: Sequence[Community]) -> None: ...

    def communities(self) -> list[Community]: ...
