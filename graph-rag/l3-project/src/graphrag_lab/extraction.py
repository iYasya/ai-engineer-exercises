"""Step 1: text to entities and relations under the fixed schema."""

from __future__ import annotations

from collections.abc import Sequence

from graphrag_lab.models import Chunk, Document, ExtractionResult, GraphSchema
from graphrag_lab.protocols import LLM


def chunk_document(doc: Document, max_words: int = 200) -> list[Chunk]:
    """Split into chunks of at most `max_words` words with stable ids `f"{doc.id}#{n}"`.

    Same text gives the same ids, so re-indexing an unchanged document is a no-op.
    An empty document gives no chunks.
    """
    raise NotImplementedError


def extract(llm: LLM, schema: GraphSchema, chunk: Chunk) -> ExtractionResult:
    """Ask the LLM for entities and relations in one chunk.

    Items whose type is outside `schema` are dropped, not repaired. Relations whose endpoints are
    not among the extracted entities are dropped too. Returns empty lists for a chunk with nothing.
    """
    raise NotImplementedError


def extract_many(llm: LLM, schema: GraphSchema, chunks: Sequence[Chunk]) -> list[ExtractionResult]:
    """`extract` for every chunk, in order. One failing chunk must not lose the rest."""
    raise NotImplementedError
