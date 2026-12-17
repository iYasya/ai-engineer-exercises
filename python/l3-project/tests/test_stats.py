"""Stats tests: one pass over records, None counts as a malformed line."""

from __future__ import annotations

import tracemalloc
from collections.abc import Iterator
from datetime import datetime, timedelta

import pytest

from log_analyzer.models import LogLevel, LogRecord, LogStats
from log_analyzer.stats import collect

START = datetime(2026, 12, 9, 10, 0, 0)


def rec(second: int, level: LogLevel = "INFO", source: str = "api") -> LogRecord:
    return LogRecord(START + timedelta(seconds=second), level, source, "msg")


class OnePass:
    """An iterable that refuses a second pass: catches `list(records)` + another loop."""

    def __init__(self, items: list[LogRecord | None]) -> None:
        self._items = items
        self.passes = 0

    def __iter__(self) -> Iterator[LogRecord | None]:
        self.passes += 1
        if self.passes > 1:
            raise AssertionError("records iterated more than once")
        return iter(self._items)


def test_counts_by_level_and_malformed() -> None:
    stats = collect([rec(0, "INFO"), None, rec(1, "ERROR"), rec(2, "INFO"), None, rec(3, "DEBUG")])
    assert stats.total == 4
    assert stats.malformed == 2
    assert stats.by_level == {"INFO": 2, "ERROR": 1, "DEBUG": 1}  # unseen levels are absent


def test_top_sources_are_ordered_and_limited() -> None:
    sources = ["db"] * 3 + ["api"] * 5 + ["cache"] * 1 + ["auth"] * 4
    records = [rec(i, source=s) for i, s in enumerate(sources)]
    assert collect(records, top=2).top_sources == [("api", 5), ("auth", 4)]
    assert collect(records).top_sources == [("api", 5), ("auth", 4), ("db", 3), ("cache", 1)]


def test_malformed_lines_do_not_count_as_sources() -> None:
    assert collect([None, rec(0, source="db"), None]).top_sources == [("db", 1)]


def test_first_and_last_timestamp() -> None:
    stats = collect([None, rec(5), rec(6), None, rec(9), None])
    assert stats.first_timestamp == START + timedelta(seconds=5)
    assert stats.last_timestamp == START + timedelta(seconds=9)


def test_single_record_is_both_first_and_last() -> None:
    stats = collect([rec(7)])
    assert stats.first_timestamp == stats.last_timestamp == START + timedelta(seconds=7)


@pytest.mark.parametrize("records", [[], [None, None]], ids=["empty", "only-malformed"])
def test_empty_input_gives_empty_stats(records: list[LogRecord | None]) -> None:
    assert collect(records) == LogStats(malformed=len(records))


def test_consumes_an_iterator_in_one_pass() -> None:
    items: list[LogRecord | None] = [rec(0, "ERROR", "db"), None, rec(1, "INFO", "api")]
    one_pass = OnePass(items)
    stats = collect(one_pass)
    assert one_pass.passes == 1
    assert stats.total == 2
    assert stats.malformed == 1
    assert stats.first_timestamp == START
    assert stats.last_timestamp == START + timedelta(seconds=1)


def test_accepts_a_generator() -> None:
    stats = collect(rec(i, source="db") for i in range(3))
    assert stats.total == 3
    assert stats.top_sources == [("db", 3)]


def test_does_not_materialise_records() -> None:
    """200k records held in a list take megabytes; streaming them stays far below 1 MB."""
    records = (rec(i, source=f"s{i % 5}") for i in range(200_000))
    tracemalloc.start()
    try:
        stats = collect(records)
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    assert stats.total == 200_000
    assert peak < 1024**2
