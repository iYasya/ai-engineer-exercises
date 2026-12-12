"""Shared data types."""

from __future__ import annotations

from datetime import UTC, date, datetime
from enum import StrEnum

from pydantic import BaseModel, ConfigDict, field_validator


class Record(BaseModel):
    """One knowledge-base row, normalised from any source.

    `key` is unique within a source (documents primary key, issue number, MinIO
    object key). `updated_at` is the source's change timestamp (UTC, timezone-aware) and the basis
    of both the watermark and the day partition. `content_hash` is `hashing.content_hash(content)`.
    """

    model_config = ConfigDict(frozen=True)

    source: str
    key: str
    updated_at: datetime
    content: str
    content_hash: str

    @field_validator("updated_at")
    @classmethod
    def _aware_utc(cls, value: datetime) -> datetime:
        """Reject naive timestamps and normalise aware ones to UTC, so `day` is the UTC date."""
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("updated_at must be timezone-aware")
        return value.astimezone(UTC)

    @property
    def day(self) -> date:
        """The partition this record belongs to: the UTC date of `updated_at`."""
        return self.updated_at.date()


class LoadStats(BaseModel):
    """Outcome of one load or backfill of one source."""

    source: str
    fetched: int = 0
    inserted: int = 0
    updated: int = 0
    unchanged: int = 0

    @property
    def loaded(self) -> int:
        """Rows actually written: `inserted + updated`. A rerun with no changes gives 0."""
        return self.inserted + self.updated


class RunStatus(StrEnum):
    SUCCESS = "success"
    FAILED = "failed"
    SKIPPED = "skipped"


class SourceRun(BaseModel):
    """What happened to one source in one orchestrated run."""

    source: str
    status: RunStatus
    attempts: int
    stats: LoadStats | None = None
    error: str | None = None
    downstream_processed: int = 0
