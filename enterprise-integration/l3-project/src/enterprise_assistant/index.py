"""Chunk index with per-chunk allowed principals (in-memory stand-in for a vector DB)."""

from __future__ import annotations

from .models import Chunk, Document


def chunk_document(doc: Document, max_chars: int = 500) -> list[Chunk]:
    """Split `doc.text` into chunks of at most `max_chars`; ids `"<doc_id>#<n>"`; every chunk
    copies `doc.allowed_principals`. An empty text yields no chunks."""
    raise NotImplementedError


class ChunkIndex:
    """Keeps chunks by document. Search is plain keyword overlap: ranking is not the point."""

    def upsert_document(self, doc: Document) -> int:
        """Replace all chunks of `doc.doc_id` (including their ACL). Returns chunks stored."""
        raise NotImplementedError

    def delete_document(self, doc_id: str) -> None:
        """Remove all chunks of the document. Unknown ids are ignored."""
        raise NotImplementedError

    def search(self, query: str, principals: frozenset[str], k: int = 5) -> list[Chunk]:
        """Top-k chunks matching `query` whose ACL intersects `principals`. The ACL filter is
        applied before the top-k cut, so a forbidden chunk never takes a slot or leaks."""
        raise NotImplementedError
