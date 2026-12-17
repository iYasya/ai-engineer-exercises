"""Output formats behind one `Protocol`: JSON and CSV."""

from __future__ import annotations

import csv
import json
from datetime import datetime
from typing import Protocol, TextIO

from log_analyzer.models import LogStats


def iso(dt: datetime | None) -> str | None:
    if dt is None:
        return None
    return dt.isoformat()


class Formatter(Protocol):
    def write(self, stats: LogStats, out: TextIO) -> None:
        """Write `stats` to `out` in this format."""
        ...


class JsonFormatter:
    """One JSON object; datetimes as ISO-8601 strings."""

    def write(self, stats: LogStats, out: TextIO) -> None:
        top_sources = [{"source": source, "count": count} for source, count in stats.top_sources]
        obj = {
            "total": stats.total,
            "malformed": stats.malformed,
            "by_level": stats.by_level,
            "top_sources": top_sources,
            "first_timestamp": iso(stats.first_timestamp),
            "last_timestamp": iso(stats.last_timestamp),
        }
        json.dump(obj, out, indent=2)
        out.write("\n")


class CsvFormatter:
    """Rows of `metric,key,value` (for example `level,ERROR,12`) with a header row."""

    def write(self, stats: LogStats, out: TextIO) -> None:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["metric", "key", "value"])
        writer.writerow(["total", "", stats.total])
        writer.writerow(["malformed", "", stats.malformed])
        for level, count in stats.by_level.items():
            writer.writerow(["level", level, count])
        for source, count in stats.top_sources:
            writer.writerow(["source", source, count])
        writer.writerow(["first_timestamp", "", iso(stats.first_timestamp)])
        writer.writerow(["last_timestamp", "", iso(stats.last_timestamp)])


FORMATTERS: dict[str, Formatter] = {"json": JsonFormatter(), "csv": CsvFormatter()}
