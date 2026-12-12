"""Domain types shared by ingestion, retrieval, generation and the API."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal


@dataclass(frozen=True, slots=True)
class Principal:
    """The caller. A document is readable if its `acl_groups` is empty (public) or shares a
    group with `groups`."""

    user_id: str
    groups: frozenset[str] = field(default_factory=frozenset)


@dataclass(frozen=True, slots=True)
class SourceDocument:
    doc_id: str  # stable across edits, e.g. the relative path
    title: str
    link: str  # URL or path shown to the user as the source
    content_hash: str  # sha256 of the raw bytes, drives re-indexing
    acl_groups: frozenset[str] = field(default_factory=frozenset)


@dataclass(frozen=True, slots=True)
class Chunk:
    chunk_id: str  # unique and stable for (doc_id, ord); this is the `id` in `<document id=...>`
    doc_id: str
    ord: int
    text: str
    link: str
    section: str | None = None  # heading path for Markdown
    page: int | None = None  # 1-based page for PDF


@dataclass(frozen=True, slots=True)
class ScoredChunk:
    chunk: Chunk
    score: float  # cosine similarity from the store, or relevance from the reranker


@dataclass(frozen=True, slots=True)
class Usage:
    input_tokens: int = 0
    output_tokens: int = 0


@dataclass(frozen=True, slots=True)
class Citation:
    chunk_id: str
    doc_id: str
    link: str
    section: str | None
    page: int | None
    quote: str | None = None  # passage from the Citations API, if used


AnswerStatus = Literal["answered", "refused", "rejected"]


@dataclass(frozen=True, slots=True)
class Answer:
    """`refused`: nothing relevant, the LLM was not called. `rejected`: the model kept citing
    ids that were not in the prompt after all regenerations. `context` is the chunks that went
    into the prompt (empty when refused); the API does not return it, the eval judge checks
    faithfulness against it."""

    status: AnswerStatus
    text: str
    citations: tuple[Citation, ...] = ()
    request_id: str = ""
    context: tuple[ScoredChunk, ...] = ()
