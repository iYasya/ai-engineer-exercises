"""Line parsing and streaming. Implement the functions below."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

from log_analyzer.models import LogRecord


def parse_line(line: str) -> LogRecord | None:
    """Parse `<ISO-8601 timestamp> <LEVEL> <source>: <message>`.

    Returns `None` for a malformed line (bad timestamp, unknown level, missing `:`)
    instead of raising, so one bad line never stops the run.
    """
    raise NotImplementedError


def read_records(path: Path) -> Iterator[LogRecord | None]:
    """Yield one parsed line at a time (`None` for a malformed one).

    Must be a generator: memory use stays flat whatever the file size.
    """
    raise NotImplementedError
