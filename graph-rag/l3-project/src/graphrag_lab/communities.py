"""Step 4: communities and their summaries, the input of global search."""

from __future__ import annotations

from graphrag_lab.models import Community, Usage
from graphrag_lab.protocols import LLM, GraphStore


def detect_communities(graph: GraphStore, min_size: int = 2) -> list[Community]:
    """Partition entities into communities over the undirected relation graph.

    Pick the algorithm yourself (connected components, label propagation, Leiden if you add a
    dependency). Deterministic for a given graph; communities smaller than `min_size` are dropped;
    ids are stable across runs.
    """
    raise NotImplementedError


def summarise_communities(
    llm: LLM, graph: GraphStore, communities: list[Community]
) -> tuple[list[Community], Usage]:
    """One LLM call per community, over its entities and relations; returns copies with `summary`.

    Summaries are written to the store with `set_communities`. Total usage is returned so the
    cost report can show what the global index costs.
    """
    raise NotImplementedError
