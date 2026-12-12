"""Domain objects shared by the three contracts. Transport schemas live next to each contract."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Literal

JobStatus = Literal["queued", "running", "succeeded", "failed"]


@dataclass(slots=True)
class Document:
    id: str
    title: str
    text: str
    version: int = 1  # bumped on every update; the REST ETag is derived from it
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))


@dataclass(slots=True)
class Chunk:
    id: str
    document_id: str
    text: str


@dataclass(slots=True)
class Conversation:
    id: str
    document_id: str


@dataclass(slots=True)
class Job:
    id: str
    status: JobStatus = "queued"
    result: str | None = None
    error: str | None = None


class NotFoundError(Exception):
    """The requested document or job does not exist."""


class InvalidArgumentError(Exception):
    """The input is well-formed but not acceptable (empty text, unknown sort field, ...)."""


class RateLimitedError(Exception):
    """The LLM provider rejected the call because of quota or rate limits."""


class UnavailableError(Exception):
    """The LLM provider or a dependency is temporarily down."""
