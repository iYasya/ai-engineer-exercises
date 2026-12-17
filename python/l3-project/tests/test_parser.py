"""Parser tests: one line at a time, malformed lines become None."""

from __future__ import annotations

import inspect
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path

import pytest

from log_analyzer.models import LogRecord
from log_analyzer.parser import parse_line, read_records


def test_parses_a_valid_line() -> None:
    assert parse_line("2026-12-09T10:00:01+00:00 ERROR db: connection lost") == LogRecord(
        timestamp=datetime(2026, 12, 9, 10, 0, 1, tzinfo=UTC),
        level="ERROR",
        source="db",
        message="connection lost",
    )


def test_parses_a_naive_timestamp_from_the_task5_generator() -> None:
    record = parse_line("2026-12-17T21:49:09 WARNING api: token expired")
    assert record is not None
    assert record.timestamp == datetime(2026, 12, 17, 21, 49, 9)
    assert record.level == "WARNING"


@pytest.mark.parametrize("level", ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"])
def test_every_known_level_parses(level: str) -> None:
    record = parse_line(f"2026-12-09T10:00:00 {level} api: x")
    assert record is not None
    assert record.level == level


@pytest.mark.parametrize(
    "line",
    [
        "",
        "   ",
        "garbage",
        "trash",
        "2026-13-40T00:00:00 INFO api: x",  # impossible date
        "2026-13-45T99:99:99 ERROR api: x",  # Task 5 bad timestamp
        "2026-12-09T10:00:00 LOUD api: x",  # unknown level
        "2026-12-09T10:00:00 ERR api: x",  # truncated level (Task 5)
        "2026-12-09T10:00:00 ALARM api: x",  # Task 5 unknown level
        "2026-12-09T10:00:00 info api: x",  # levels are upper case
        "2026-12-09T10:00:00 api: x",  # no level (Task 5)
        "2026-12-09T10:00:00 INFO api x",  # no colon after the source
        "2026-12-09T10:00:00 INFO",  # nothing after the level
        "2026-12-09T10:00:00 INFO : x",  # empty source
        "2026-12-09T10:00:00 INFO api: ",  # empty message
        "2026-12-09T10:00:00 INFO api: \n",  # empty message before the newline
    ],
)
def test_malformed_line_returns_none(line: str) -> None:
    assert parse_line(line) is None


def test_message_may_contain_colons() -> None:
    record = parse_line("2026-12-09T10:00:00 ERROR db: retry: attempt 3: failed")
    assert record is not None
    assert record.source == "db"
    assert record.message == "retry: attempt 3: failed"


def test_trailing_newline_is_not_part_of_the_message() -> None:
    record = parse_line("2026-12-09T10:00:00 INFO api: done\n")
    assert record is not None
    assert record.message == "done"


def test_read_records_is_a_lazy_generator(tmp_path: Path) -> None:
    assert inspect.isgeneratorfunction(read_records)
    missing = tmp_path / "missing.log"
    records = read_records(missing)  # nothing is opened yet
    with pytest.raises(FileNotFoundError):
        next(records)


def test_read_records_yields_none_for_bad_lines(sample_log: Path) -> None:
    records = list(read_records(sample_log))
    assert len(records) == 5
    assert records[2] is None
    assert [r.source for r in records if r is not None] == ["api", "db", "api", "worker"]
    assert records[1] is not None
    assert records[1].message == "connection lost"


def test_read_records_counts_empty_lines_as_malformed(
    write_log: Callable[[list[str]], Path],
) -> None:
    path = write_log(["2026-12-09T10:00:00 INFO api: x", "", "2026-12-09T10:00:01 INFO api: y"])
    assert [r is None for r in read_records(path)] == [False, True, False]
