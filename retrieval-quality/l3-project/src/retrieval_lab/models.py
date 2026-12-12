"""Shared data types."""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, Field


class Chunk(BaseModel, frozen=True):
    chunk_id: str
    doc_id: str
    tenant_id: str
    category: str
    text: str


class Strategy(StrEnum):
    SEMANTIC = "semantic"
    KEYWORD = "keyword"
    HYBRID = "hybrid"
    HYBRID_RERANK = "hybrid_rerank"


class Filters(BaseModel, frozen=True):
    """`tenant_id` is mandatory: a search without a tenant must be impossible to express.
    `categories=None` means any category."""

    tenant_id: str
    categories: frozenset[str] | None = None


class StageScore(BaseModel, frozen=True):
    """One stage's view of a hit, e.g. stage `dense`, `keyword`, `rrf`, `rerank`."""

    stage: str
    score: float
    rank: int  # 1-based


class Hit(BaseModel):
    chunk: Chunk
    score: float  # final score after the last stage
    stages: list[StageScore] = Field(default_factory=list)  # filled only in debug mode


class RewriteMode(StrEnum):
    OFF = "off"
    STANDALONE = "standalone"
    MULTI_QUERY = "multi_query"


class RetrievalConfig(BaseModel, frozen=True):
    """Everything that selects a pipeline; the experiment varies only this."""

    strategy: Strategy = Strategy.HYBRID
    rewrite: RewriteMode = RewriteMode.OFF
    top_k: int = 10
    candidates: int = 50  # per branch, before fusion / rerank
    rrf_k: int = 60
    debug: bool = False


class SearchRequest(BaseModel, frozen=True):
    query: str
    filters: Filters
    history: list[str] = Field(default_factory=list)  # earlier user turns, for rewriting


class LabelledQuery(BaseModel, frozen=True):
    query_id: str
    query: str
    tenant_id: str
    relevant: dict[str, int]  # chunk_id -> graded relevance (1 = relevant, 2 = highly)
    history: list[str] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)  # e.g. "error-code", "conversational"
