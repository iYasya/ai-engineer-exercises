"""Output formats behind one `Protocol`. Implement the classes below."""

from __future__ import annotations

from typing import Protocol, TextIO

from log_analyzer.models import LogStats


class Formatter(Protocol):
    def write(self, stats: LogStats, out: TextIO) -> None:
        """Write `stats` to `out` in this format."""
        ...


class JsonFormatter:
    """One JSON object; datetimes as ISO-8601 strings."""

    def write(self, stats: LogStats, out: TextIO) -> None:
        raise NotImplementedError


class CsvFormatter:
    """Rows of `metric,key,value` (for example `level,ERROR,12`) with a header row."""

    def write(self, stats: LogStats, out: TextIO) -> None:
        raise NotImplementedError


FORMATTERS: dict[str, Formatter] = {"json": JsonFormatter(), "csv": CsvFormatter()}
