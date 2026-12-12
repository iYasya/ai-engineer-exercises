"""Shared data types. Change them if your design needs it."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

from pydantic import BaseModel


@dataclass(frozen=True, slots=True)
class Document:
    id: str
    text: str
    version: int = 1


@dataclass(frozen=True, slots=True)
class Chunk:
    id: str
    doc_id: str
    text: str


@dataclass(frozen=True, slots=True)
class GraphSchema:
    """The fixed schema: extraction must not invent types outside it."""

    entity_types: frozenset[str]
    relation_types: frozenset[str]


@dataclass(frozen=True, slots=True)
class Entity:
    id: str  # stable id derived from the normalised name and type
    name: str
    type: str
    aliases: frozenset[str] = frozenset()
    description: str = ""


@dataclass(frozen=True, slots=True)
class Relation:
    source_id: str
    target_id: str
    type: str
    evidence: str = ""


class ExtractedEntity(BaseModel):
    """What the LLM returns for one entity (structured output)."""

    name: str
    type: str
    description: str = ""


class ExtractedRelation(BaseModel):
    source: str  # entity name as written in the text
    target: str
    type: str
    evidence: str = ""


class ExtractionResult(BaseModel):
    entities: list[ExtractedEntity]
    relations: list[ExtractedRelation]


@dataclass(frozen=True, slots=True)
class Community:
    id: str
    entity_ids: frozenset[str]
    summary: str = ""


@dataclass(slots=True)
class Usage:
    """Tokens and wall time spent by one operation; add them up for the cost report."""

    input_tokens: int = 0
    output_tokens: int = 0
    embedding_calls: int = 0
    seconds: float = 0.0


class RetrievalMode(StrEnum):
    VECTOR = "vector"
    LOCAL = "local"
    GLOBAL = "global"
    HYBRID = "hybrid"


@dataclass(frozen=True, slots=True)
class RetrievedContext:
    """What a retriever hands to the answer step; `sources` are chunk or entity ids."""

    text: str
    sources: tuple[str, ...]
    usage: Usage = field(default_factory=Usage)


@dataclass(frozen=True, slots=True)
class Answer:
    text: str
    mode: RetrievalMode
    context: RetrievedContext
    usage: Usage
