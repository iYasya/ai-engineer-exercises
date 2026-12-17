"""Aggregation: one pass over parsed records into `LogStats`."""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterable

from log_analyzer.models import LogLevel, LogRecord, LogStats


def collect(records: Iterable[LogRecord | None], *, top: int = 10) -> LogStats:
    """Aggregate in a single pass: counts by level, the `top` sources, first/last timestamp.

    `None` items count as malformed lines. Never materialise `records` into a list.
    """
    total = 0
    malformed = 0
    first_timestamp = None
    last_timestamp = None
    by_level: Counter[LogLevel] = Counter()
    by_source: Counter[str] = Counter()
    for record in records:
        if record is None:
            malformed += 1
        else:
            total += 1
            if first_timestamp is None or record.timestamp < first_timestamp:
                first_timestamp = record.timestamp
            if last_timestamp is None or record.timestamp > last_timestamp:
                last_timestamp = record.timestamp
            by_level[record.level] += 1
            by_source[record.source] += 1
    top_sources = by_source.most_common(top)
    return LogStats(
        total=total,
        malformed=malformed,
        first_timestamp=first_timestamp,
        last_timestamp=last_timestamp,
        by_level=dict(by_level),
        top_sources=top_sources,
    )
