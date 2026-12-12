"""Offline path: bytes -> text sections -> chunks -> embeddings -> store."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Literal

from rag_service.models import Chunk, SourceDocument
from rag_service.protocols import Embedder, VectorStore


@dataclass(frozen=True, slots=True)
class Section:
    """A contiguous piece of extracted text with where it came from."""

    text: str
    heading: str | None = None  # Markdown heading path, e.g. "Install > Docker"
    page: int | None = None  # PDF page, 1-based


@dataclass(frozen=True, slots=True)
class RawDocument:
    doc_id: str
    title: str
    link: str
    content: bytes
    media_type: Literal["text/markdown", "application/pdf"]
    acl_groups: frozenset[str] = frozenset()


def extract_markdown(content: bytes) -> list[Section]:
    """Split by headings keeping the heading path; drop front matter and empty sections.

    Raises `ValueError` for non-UTF-8 input."""
    raise NotImplementedError


def extract_pdf(content: bytes) -> list[Section]:
    """One section per non-empty page (`page` set). Raises `ValueError` for an unreadable PDF.
    A scanned PDF with no text layer yields no sections (decide: error or skip, and log)."""
    raise NotImplementedError


def chunk_sections(
    doc_id: str,
    link: str,
    sections: Sequence[Section],
    *,
    max_tokens: int,
    overlap_tokens: int,
    count_tokens: Callable[[str], int],
) -> list[Chunk]:
    """Chunks of at most `max_tokens` with `overlap_tokens` overlap inside a section (never
    across sections). `chunk_id` is deterministic for the same input, `ord` is 0-based and
    contiguous. Empty input -> []. Raises `ValueError` if overlap >= max_tokens."""
    raise NotImplementedError


IndexStatus = Literal["added", "updated", "unchanged"]


@dataclass(frozen=True, slots=True)
class IndexResult:
    doc_id: str
    status: IndexStatus
    chunks: int


class Indexer:
    def __init__(
        self,
        embedder: Embedder,
        store: VectorStore,
        *,
        max_tokens: int,
        overlap_tokens: int,
        count_tokens: Callable[[str], int],
    ) -> None:
        raise NotImplementedError

    async def index(self, raw: RawDocument) -> IndexResult:
        """Hash the bytes (`SourceDocument.content_hash`); same hash as in the store ->
        `unchanged`, no embedding calls. Otherwise extract, chunk, embed only this document
        and replace its chunks (`updated` if it existed, else `added`)."""
        raise NotImplementedError

    async def remove(self, doc_id: str) -> int:
        """Delete the document from the index; return removed chunks (0 for an unknown id)."""
        raise NotImplementedError


def build_source_document(raw: RawDocument) -> SourceDocument:
    raise NotImplementedError
