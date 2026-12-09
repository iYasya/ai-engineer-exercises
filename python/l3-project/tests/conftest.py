"""Shared fixtures: small log files written to `tmp_path`."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

SAMPLE_LINES = [
    "2026-12-09T10:00:00+00:00 INFO api: request started",
    "2026-12-09T10:00:01+00:00 ERROR db: connection lost",
    "not a log line",
    "2026-12-09T10:00:02+00:00 WARNING api: slow response",
    "2026-12-09T10:00:03+00:00 INFO worker: job done",
]


@pytest.fixture
def write_log(tmp_path: Path) -> Callable[[list[str]], Path]:
    """`write_log(lines)` writes the lines to a file and returns its path."""

    def write(lines: list[str]) -> Path:
        path = tmp_path / "app.log"
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return path

    return write


@pytest.fixture
def sample_log(write_log: Callable[[list[str]], Path]) -> Path:
    return write_log(SAMPLE_LINES)
