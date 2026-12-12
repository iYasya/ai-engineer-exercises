"""In-memory stand-ins, so every test runs without Neo4j, a vector DB or a model.

Test infrastructure, already working. `ScriptedLLM` answers from a queue of canned replies and
counts tokens as `len(text.split())`. `HashEmbedder` makes bag-of-words vectors, so texts that
share words are similar, deterministically. The graph store is dict-based; extend it if your
tests need more.
"""

from __future__ import annotations

import hashlib
import math
from collections import deque
from collections.abc import Sequence
from dataclasses import replace

from pydantic import BaseModel

from graphrag_lab.models import Community, Entity, Relation, Usage
from graphrag_lab.protocols import T


class ScriptedLLM:
    def __init__(self, replies: Sequence[str | BaseModel]) -> None:
        self._replies = deque(replies)
        self.calls: list[tuple[str, str]] = []

    def _next(self, system: str, prompt: str) -> str | BaseModel:
        self.calls.append((system, prompt))
        if not self._replies:
            raise AssertionError("ScriptedLLM ran out of replies")
        return self._replies.popleft()

    def complete(self, system: str, prompt: str) -> tuple[str, Usage]:
        reply = self._next(system, prompt)
        assert isinstance(reply, str), "scripted a model, but complete() was called"
        return reply, Usage(len(prompt.split()), len(reply.split()))

    def extract(self, system: str, prompt: str, model: type[T]) -> tuple[T, Usage]:
        reply = self._next(system, prompt)
        assert isinstance(reply, model), f"scripted {type(reply).__name__}, wanted {model.__name__}"
        return reply, Usage(len(prompt.split()), 20)


class HashEmbedder:
    def __init__(self, dim: int = 64) -> None:
        self.dim = dim
        self.calls = 0

    def embed(self, texts: Sequence[str]) -> list[list[float]]:
        self.calls += 1
        out: list[list[float]] = []
        for text in texts:
            vec = [0.0] * self.dim
            for word in text.lower().split():
                vec[int(hashlib.md5(word.encode()).hexdigest(), 16) % self.dim] += 1.0
            norm = math.sqrt(sum(x * x for x in vec)) or 1.0
            out.append([x / norm for x in vec])
        return out


class InMemoryVectorStore:
    def __init__(self) -> None:
        self._vectors: dict[str, list[float]] = {}

    def upsert(self, ids: Sequence[str], vectors: Sequence[Sequence[float]]) -> None:
        for i, v in zip(ids, vectors, strict=True):
            self._vectors[i] = list(v)

    def delete(self, ids: Sequence[str]) -> None:
        for i in ids:
            self._vectors.pop(i, None)

    def search(self, vector: Sequence[float], k: int) -> list[tuple[str, float]]:
        scored = [
            (i, sum(a * b for a, b in zip(vector, v, strict=True)))
            for i, v in self._vectors.items()
        ]
        return sorted(scored, key=lambda p: p[1], reverse=True)[:k]


class InMemoryGraphStore:
    def __init__(self) -> None:
        self._entities: dict[str, Entity] = {}
        self._entity_docs: dict[str, set[str]] = {}
        self._relations: dict[Relation, set[str]] = {}
        self._communities: list[Community] = []

    def upsert_entity(self, entity: Entity, doc_id: str) -> None:
        old = self._entities.get(entity.id)
        if old is not None:  # keep aliases gathered by earlier merges
            entity = replace(entity, aliases=old.aliases | entity.aliases)
        self._entities[entity.id] = entity
        self._entity_docs.setdefault(entity.id, set()).add(doc_id)

    def upsert_relation(self, relation: Relation, doc_id: str) -> None:
        self._relations.setdefault(relation, set()).add(doc_id)

    def remove_document(self, doc_id: str) -> None:
        for docs in (*self._entity_docs.values(), *self._relations.values()):
            docs.discard(doc_id)
        self._relations = {r: d for r, d in self._relations.items() if d}
        for eid in [e for e, d in self._entity_docs.items() if not d]:
            del self._entity_docs[eid], self._entities[eid]
        # edges must not dangle
        self._relations = {
            r: d
            for r, d in self._relations.items()
            if r.source_id in self._entities and r.target_id in self._entities
        }

    def merge_entities(self, keep_id: str, drop_id: str) -> None:
        keep, drop = self._entities[keep_id], self._entities.pop(drop_id)
        self._entities[keep_id] = replace(keep, aliases=keep.aliases | {drop.name} | drop.aliases)
        self._entity_docs[keep_id] |= self._entity_docs.pop(drop_id)
        merged: dict[Relation, set[str]] = {}
        for r, docs in self._relations.items():
            src = keep_id if r.source_id == drop_id else r.source_id
            dst = keep_id if r.target_id == drop_id else r.target_id
            if src != dst:
                merged.setdefault(replace(r, source_id=src, target_id=dst), set()).update(docs)
        self._relations = merged

    def entities(self) -> list[Entity]:
        return list(self._entities.values())

    def relations(self) -> list[Relation]:
        return list(self._relations)

    def mentions(self, doc_id: str) -> list[str]:
        return [e for e, docs in self._entity_docs.items() if doc_id in docs]

    def neighbourhood(self, entity_ids: Sequence[str], hops: int) -> list[Relation]:
        seen, frontier, found = set(entity_ids), set(entity_ids), set[Relation]()
        for _ in range(hops):
            nxt: set[str] = set()
            for r in self._relations:
                if r.source_id in frontier or r.target_id in frontier:
                    found.add(r)
                    nxt |= {r.source_id, r.target_id}
            frontier, seen = nxt - seen, seen | nxt
        return list(found)

    def set_communities(self, communities: Sequence[Community]) -> None:
        self._communities = list(communities)

    def communities(self) -> list[Community]:
        return list(self._communities)
