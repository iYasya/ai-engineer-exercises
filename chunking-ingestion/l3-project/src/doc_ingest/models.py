"""Shared data types. Change them if your design needs it."""

from __future__ import annotations

import enum
from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class Page:
    """One page of extracted text. Markdown and HTML documents are a single page `1`."""

    number: int
    text: str


@dataclass(frozen=True)
class SourceDocument:
    """A file found in the source folder or repository."""

    document_id: str  # stable: path relative to the source root
    path: Path
    source_url: str  # where a citation points, e.g. a repository blob URL or file:// URL
    content_hash: str  # sha256 of the raw bytes


@dataclass(frozen=True)
class ExtractedDocument:
    """Loader output: text per page plus the document it came from."""

    source: SourceDocument
    pages: tuple[Page, ...]


@dataclass(frozen=True)
class ChunkMetadata:
    """Everything needed to cite a chunk and to trace it back to the original."""

    document_id: str
    source_url: str
    page: int
    section: tuple[str, ...]  # heading path, e.g. ("Install", "Docker")
    start_char: int  # offset in the page text
    end_char: int
    content_hash: str  # hash of the chunk text, not of the document
    embedding_model: str
    position: int  # index of the chunk inside the document


@dataclass(frozen=True)
class Chunk:
    """A piece of text and its metadata. `chunk_id` must be deterministic (see `sync.chunk_id`)."""

    chunk_id: str
    text: str
    metadata: ChunkMetadata
    embedding: tuple[float, ...] | None = None


class DocumentStatus(enum.StrEnum):
    PENDING = "pending"
    INDEXED = "indexed"
    FAILED = "failed"
    DELETED = "deleted"


@dataclass
class DocumentOutcome:
    document_id: str
    status: DocumentStatus
    attempts: int = 0
    error: str | None = None
    chunk_count: int = 0


@dataclass
class IngestReport:
    """Result of one sync run."""

    outcomes: list[DocumentOutcome] = field(default_factory=list)
    skipped_unchanged: list[str] = field(default_factory=list)
    embedding_calls: int = 0
