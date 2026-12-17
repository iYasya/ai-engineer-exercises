"""Line parsing and streaming: one log line at a time, malformed lines become `None`."""

from __future__ import annotations

from collections.abc import Iterator
from datetime import datetime
from pathlib import Path
from typing import TypeIs, get_args

from log_analyzer.models import LogLevel, LogRecord

LEVELS: frozenset[str] = frozenset(get_args(LogLevel))


def is_level(value: str) -> TypeIs[LogLevel]:
    return value in LEVELS


def parse_line(line: str) -> LogRecord | None:
    """Parse one line in the format described in the README.

    Returns `None` for a malformed line (bad timestamp, unknown level, missing `: `,
    empty source or message) instead of raising, so one bad line never stops the run.
    """
    try:
        dt, level, source_msg = line.split(" ", 2)
        if not is_level(level):
            return None
        timestamp = datetime.fromisoformat(dt)
        source, message = source_msg.rstrip("\n").split(": ", 1)
        if source == "" or message == "":
            return None
        return LogRecord(timestamp, level, source, message)
    except ValueError:
        return None


def read_records(path: Path) -> Iterator[LogRecord | None]:
    """Yield one parsed line at a time (`None` for a malformed one).

    A generator: memory use stays flat whatever the file size.
    """
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield parse_line(line)
