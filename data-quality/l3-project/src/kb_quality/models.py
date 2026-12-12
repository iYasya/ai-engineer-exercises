"""Shared data types. Change them if your design needs it."""

from __future__ import annotations

import enum
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any

Row = dict[str, Any]  # one record at a boundary: a raw row, a parsed document or a chunk


class Boundary(enum.StrEnum):
    RAW = "raw"
    PARSED = "parsed"
    CHUNKS = "chunks"


class Severity(enum.StrEnum):
    BLOCKING = "blocking"  # a failure stops publishing to the index
    WARNING = "warning"  # a failure is reported only


class CheckKind(enum.StrEnum):
    SCHEMA = "schema"
    UNIQUENESS = "uniqueness"
    FRESHNESS = "freshness"
    VOLUME = "volume"
    TEXT_QUALITY = "text_quality"


@dataclass(frozen=True)
class CheckSpec:
    """One versioned check of a boundary. Changing `params` means bumping `version`."""

    name: str  # unique inside a boundary, e.g. "document_id_unique"
    version: int
    kind: CheckKind
    severity: Severity
    params: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class RowFailure:
    """One row that failed one check. `row_id` is the row's own key, `index` its position."""

    index: int
    row_id: str | None
    reason: str


@dataclass(frozen=True)
class CheckResult:
    check: CheckSpec
    passed: bool
    checked: int  # rows looked at (or 1 for dataset-level checks such as volume)
    failures: tuple[RowFailure, ...] = ()
    detail: str = ""  # dataset-level checks put the numbers here, e.g. "40% below median"


@dataclass(frozen=True)
class QuarantineEntry:
    """A rejected record with enough context to find and fix its cause."""

    run_id: str
    boundary: Boundary
    check_name: str
    check_version: int
    row_id: str | None
    reason: str
    payload: Row
    rejected_at: datetime


@dataclass(frozen=True)
class BoundaryReport:
    """Outcome of running the suite of one boundary."""

    run_id: str
    boundary: Boundary
    results: tuple[CheckResult, ...]
    clean_rows: tuple[Row, ...]  # rows that passed every check and may move on
    blocked: bool  # True if any BLOCKING check failed
