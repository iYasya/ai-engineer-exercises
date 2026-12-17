"""Formatter tests: the agreed JSON and CSV layouts, empty stats, the shared Protocol."""

from __future__ import annotations

import csv
import io
import json
from datetime import datetime

import pytest

from log_analyzer.formatters import FORMATTERS, CsvFormatter, Formatter, JsonFormatter
from log_analyzer.models import LogStats

STATS = LogStats(
    total=6,
    malformed=2,
    by_level={"INFO": 3, "ERROR": 2, "DEBUG": 1},
    top_sources=[("api", 4), ("db", 2)],
    first_timestamp=datetime(2026, 12, 17, 21, 49, 5),
    last_timestamp=datetime(2027, 1, 11, 10, 42, 24),
)


def render(formatter: Formatter, stats: LogStats) -> str:
    out = io.StringIO()
    formatter.write(stats, out)
    return out.getvalue()


def csv_rows(text: str) -> list[list[str]]:
    return list(csv.reader(io.StringIO(text)))


def test_json_output_round_trips() -> None:
    assert json.loads(render(JsonFormatter(), STATS)) == {
        "total": 6,
        "malformed": 2,
        "by_level": {"INFO": 3, "ERROR": 2, "DEBUG": 1},
        "top_sources": [{"source": "api", "count": 4}, {"source": "db", "count": 2}],
        "first_timestamp": "2026-12-17T21:49:05",
        "last_timestamp": "2027-01-11T10:42:24",
    }


def test_json_empty_stats_use_null_and_empty_collections() -> None:
    assert json.loads(render(JsonFormatter(), LogStats())) == {
        "total": 0,
        "malformed": 0,
        "by_level": {},
        "top_sources": [],
        "first_timestamp": None,
        "last_timestamp": None,
    }


def test_csv_output_has_header_and_rows() -> None:
    assert csv_rows(render(CsvFormatter(), STATS)) == [
        ["metric", "key", "value"],
        ["total", "", "6"],
        ["malformed", "", "2"],
        ["level", "INFO", "3"],
        ["level", "ERROR", "2"],
        ["level", "DEBUG", "1"],
        ["source", "api", "4"],
        ["source", "db", "2"],
        ["first_timestamp", "", "2026-12-17T21:49:05"],
        ["last_timestamp", "", "2027-01-11T10:42:24"],
    ]


def test_csv_empty_stats_leave_timestamps_blank() -> None:
    assert csv_rows(render(CsvFormatter(), LogStats())) == [
        ["metric", "key", "value"],
        ["total", "", "0"],
        ["malformed", "", "0"],
        ["first_timestamp", "", ""],
        ["last_timestamp", "", ""],
    ]


def test_csv_quotes_a_source_with_a_comma() -> None:
    stats = LogStats(total=1, top_sources=[('billing,eu "west"', 1)])
    assert ["source", 'billing,eu "west"', "1"] in csv_rows(render(CsvFormatter(), stats))


def test_every_formatter_satisfies_the_protocol() -> None:
    assert set(FORMATTERS) == {"json", "csv"}
    implementations: list[Formatter] = [JsonFormatter(), CsvFormatter()]  # checked by mypy
    for formatter in implementations:
        assert type(formatter) in {type(f) for f in FORMATTERS.values()}


@pytest.mark.parametrize("name", sorted(FORMATTERS))
def test_formatters_write_only_to_the_given_stream(
    name: str, capsys: pytest.CaptureFixture[str]
) -> None:
    assert render(FORMATTERS[name], STATS)
    assert capsys.readouterr().out == ""
