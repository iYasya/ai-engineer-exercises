"""Aggregation. Implement the function below."""

from __future__ import annotations

from collections.abc import Iterable

from log_analyzer.models import LogRecord, LogStats


def collect(records: Iterable[LogRecord | None], *, top: int = 10) -> LogStats:
    """Aggregate in a single pass: counts by level, the `top` sources, first/last timestamp.

    `None` items count as malformed lines. Never materialise `records` into a list.
    """
    raise NotImplementedError
