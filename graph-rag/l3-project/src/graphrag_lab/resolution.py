"""Step 2: entity resolution. "OpenAI", "OpenAI Inc." and "Open AI" must become one node."""

from __future__ import annotations

from dataclasses import dataclass

from graphrag_lab.models import Entity
from graphrag_lab.protocols import Embedder, GraphStore


def normalise_name(name: str) -> str:
    """Lowercase, strip punctuation, spaces and legal suffixes (inc, ltd, llc, gmbh...).

    "OpenAI Inc." and "Open AI" both give "openai".
    """
    raise NotImplementedError


def entity_id(name: str, type_: str) -> str:
    """Stable id from the normalised name and the type, so the same entity gets the same id."""
    raise NotImplementedError


@dataclass(frozen=True, slots=True)
class MergeDecision:
    keep_id: str
    drop_id: str
    similarity: float


def find_merges(
    entities: list[Entity], embedder: Embedder, threshold: float
) -> list[MergeDecision]:
    """Pairs of the same type to merge: equal normalised name, or embedding cosine >= threshold.

    Entities of different types never merge. The result is deterministic, and a chain a~b~c
    collapses onto one `keep_id` (no merge into an id that is itself dropped).
    """
    raise NotImplementedError


def resolve(store: GraphStore, embedder: Embedder, threshold: float) -> list[MergeDecision]:
    """Apply `find_merges` to the store through `store.merge_entities`; return what was merged.

    Idempotent: a second run on the result merges nothing.
    """
    raise NotImplementedError
