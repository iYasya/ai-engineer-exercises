"""Domain types. Change them if your design needs to; keep them typed and immutable."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal

LogLevel = Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]


@dataclass(frozen=True, slots=True)
class LogRecord:
    """One parsed line: `<ISO-8601 timestamp> <LEVEL> <source>: <message>`."""

    timestamp: datetime
    level: LogLevel
    source: str
    message: str


@dataclass(frozen=True, slots=True)
class LogStats:
    total: int = 0  # parsed records
    malformed: int = 0  # lines that did not parse
    by_level: dict[LogLevel, int] = field(default_factory=dict)
    top_sources: list[tuple[str, int]] = field(default_factory=list)  # most frequent first
    first_timestamp: datetime | None = None
    last_timestamp: datetime | None = None
