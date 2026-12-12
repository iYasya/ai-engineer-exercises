"""Shared data types."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

from pydantic import BaseModel, ConfigDict


class Document(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: str
    text: str


@dataclass(frozen=True)
class SearchHit:
    doc_id: str
    score: float
    rank: int  # 1-based


@dataclass(frozen=True)
class LabelledQuery:
    """A query with the ids of the documents that answer it."""

    query: str
    relevant_ids: frozenset[str]
    kind: Literal["paraphrase", "exact_name"] = "paraphrase"
    """The report query set is half paraphrases, half exact names such as `Depends`."""


@dataclass(frozen=True)
class IndexMeta:
    """Stored next to the vectors; a query must match `model` and `dimensions`."""

    model: str
    dimensions: int
    doc_ids: list[str] = field(default_factory=list)
    # doc id -> cache key, so a rerun can tell which documents changed.
    content_keys: dict[str, str] = field(default_factory=dict)
