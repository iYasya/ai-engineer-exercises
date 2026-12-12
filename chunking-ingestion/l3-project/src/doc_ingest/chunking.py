"""Chunking strategies. Two strategies are required so the report can compare them."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from doc_ingest.models import Chunk, ExtractedDocument


class TokenCounter(Protocol):
    def count(self, text: str) -> int: ...


class WhitespaceTokenCounter:
    """Test infrastructure, already working: one token per whitespace-separated word.
    Swap for a real tokenizer in production code."""

    def count(self, text: str) -> int:
        return len(text.split())


@dataclass(frozen=True)
class ChunkingConfig:
    max_tokens: int = 512
    overlap_ratio: float = 0.15  # 0.0 <= ratio < 1.0, share of max_tokens repeated
    embedding_model: str = "fake-embed-v1"


class Chunker(Protocol):
    name: str

    def chunk(self, doc: ExtractedDocument) -> list[Chunk]: ...


class FixedSizeChunker:
    """Baseline: windows of `max_tokens` with overlap, ignoring structure, per page.

    Contract: no chunk exceeds `max_tokens`; consecutive chunks of a page share
    `overlap_ratio * max_tokens` tokens; `start_char`/`end_char` slice the page text back to the
    chunk text; `section` is empty. Raises `ValueError` for an invalid config.
    """

    name = "fixed"

    def __init__(self, config: ChunkingConfig, counter: TokenCounter) -> None:
        raise NotImplementedError

    def chunk(self, doc: ExtractedDocument) -> list[Chunk]:
        raise NotImplementedError


class StructureAwareChunker:
    """Cuts Markdown at headings, never inside a fenced code block or a table.

    Contract: `section` holds the heading path (`("Install", "Docker")`); a block longer than
    `max_tokens` that cannot be split safely (code block, table) stays whole in one oversized
    chunk; prose blocks are packed up to `max_tokens` and split with overlap; chunks never
    span two sections; `position` is dense and in document order; `chunk_id` is derived from
    `document_id` and `position`.
    """

    name = "structure"

    def __init__(self, config: ChunkingConfig, counter: TokenCounter) -> None:
        raise NotImplementedError

    def chunk(self, doc: ExtractedDocument) -> list[Chunk]:
        raise NotImplementedError
