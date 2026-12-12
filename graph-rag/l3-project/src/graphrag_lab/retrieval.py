"""Step 5: four retrieval strategies behind one interface, plus answer generation."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Protocol

from graphrag_lab.models import Answer, RetrievalMode, RetrievedContext
from graphrag_lab.protocols import LLM, Embedder, GraphStore, VectorStore


class Retriever(Protocol):
    mode: RetrievalMode

    def retrieve(self, question: str) -> RetrievedContext: ...


class VectorRetriever:
    """Plain RAG: embed the question, take the top-k chunks.

    `chunk_texts` is a live view, normally `GraphIndexer.chunk_texts`.
    """

    mode = RetrievalMode.VECTOR

    def __init__(
        self,
        embedder: Embedder,
        vectors: VectorStore,
        chunk_texts: Mapping[str, str],
        k: int = 5,
    ) -> None:
        raise NotImplementedError

    def retrieve(self, question: str) -> RetrievedContext:
        raise NotImplementedError


class LocalGraphRetriever:
    """Local search: entities named in the question, plus their relations within `hops`."""

    mode = RetrievalMode.LOCAL

    def __init__(self, graph: GraphStore, hops: int = 2) -> None:
        raise NotImplementedError

    def retrieve(self, question: str) -> RetrievedContext:
        """Match entities by name or alias; no match gives an empty context, not an error."""
        raise NotImplementedError


class GlobalGraphRetriever:
    """Global search: map over community summaries, reduce to one context."""

    mode = RetrievalMode.GLOBAL

    def __init__(self, llm: LLM, graph: GraphStore, max_communities: int = 20) -> None:
        raise NotImplementedError

    def retrieve(self, question: str) -> RetrievedContext:
        """Map step: one LLM call per community returning partial findings (or nothing)."""
        raise NotImplementedError


class HybridRetriever:
    """Vector seeds, then the entities in the seed chunks, then the graph up to `hops`.

    `chunk_entities` is a live view, normally `GraphIndexer.chunk_entities`.
    """

    mode = RetrievalMode.HYBRID

    def __init__(
        self,
        vector: VectorRetriever,
        graph: GraphStore,
        chunk_entities: Mapping[str, Sequence[str]],
        hops: int = 2,
    ) -> None:
        raise NotImplementedError

    def retrieve(self, question: str) -> RetrievedContext:
        raise NotImplementedError


class RagService:
    """One entry point for all modes, so eval and reports treat them the same."""

    def __init__(self, llm: LLM, retrievers: list[Retriever]) -> None:
        raise NotImplementedError

    def answer(self, question: str, mode: RetrievalMode) -> Answer:
        """Retrieve, then answer only from the context; `usage` includes retrieval and answer.

        Raises: `KeyError` for a mode without a retriever.
        """
        raise NotImplementedError
