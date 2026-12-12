"""Step 3: build the graph and update it incrementally when a document changes."""

from __future__ import annotations

from dataclasses import dataclass, field

from graphrag_lab.models import Document, GraphSchema, Usage
from graphrag_lab.protocols import LLM, Embedder, GraphStore, VectorStore


@dataclass(slots=True)
class IndexReport:
    """What one call did, for the cost report: `chunks_extracted` is the number of LLM calls."""

    doc_id: str
    chunks_extracted: int = 0
    chunks_reused: int = 0
    nodes_before: int = 0
    nodes_after: int = 0
    usage: Usage = field(default_factory=Usage)


class GraphIndexer:
    """Owns the chunk bookkeeping that the graph and vector stores do not keep.

    `chunk_texts` (chunk id -> text) and `chunk_entities` (chunk id -> entity ids extracted from
    it) are kept up to date by `index`, `update` and `delete` (merged ids re-pointed after
    entity resolution); pass them to `VectorRetriever` and
    `HybridRetriever`, which read them as live views, so retrieval never sees stale chunks.
    """

    chunk_texts: dict[str, str]
    chunk_entities: dict[str, list[str]]

    def __init__(
        self,
        llm: LLM,
        embedder: Embedder,
        graph: GraphStore,
        vectors: VectorStore,
        schema: GraphSchema,
        merge_threshold: float = 0.9,
    ) -> None:
        raise NotImplementedError

    def index(self, doc: Document) -> IndexReport:
        """Chunk, embed into the vector store, extract, upsert into the graph, resolve entities.

        Indexing a document already indexed with the same text changes nothing and calls no LLM.
        """
        raise NotImplementedError

    def update(self, doc: Document) -> IndexReport:
        """Replace one document without rebuilding: only chunks whose text changed are re-extracted.

        Facts asserted only by the old version disappear (`remove_document` semantics); facts
        also asserted by other documents stay. Unknown `doc.id` behaves like `index`.
        """
        raise NotImplementedError

    def delete(self, doc_id: str) -> IndexReport:
        """Remove a document from the graph and its chunks from the vector store."""
        raise NotImplementedError
