"""Request, response and row models shared by the API, the store and the benchmark."""

from __future__ import annotations

from dataclasses import dataclass
from uuid import UUID

from pydantic import BaseModel, Field

EMBEDDING_DIM = 1536
"""Dimension of `Qdrant/dbpedia-entities-openai3-text-embedding-3-large-1536-100K` (the 100k
vectors of the benchmark) and of the `vector(1536)` column. Unit fakes and fixtures take a small
dimension through their `dim` parameter instead."""


@dataclass(frozen=True)
class Chunk:
    """One stored vector with its filterable metadata."""

    id: UUID
    tenant_id: str
    doc_type: str
    content: str
    embedding: tuple[float, ...]


class SearchRequest(BaseModel):
    """Body of `POST /search`."""

    tenant_id: str = Field(min_length=1)
    doc_types: list[str] | None = None
    """`None` means any document type; an empty list is a validation error."""
    vector: list[float]
    k: int = Field(default=10, ge=1, le=100)


class SearchHit(BaseModel):
    id: UUID
    doc_type: str
    content: str
    distance: float
    """Cosine distance (`<=>`): 0 is identical, smaller is closer."""


class SearchResponse(BaseModel):
    hits: list[SearchHit]
