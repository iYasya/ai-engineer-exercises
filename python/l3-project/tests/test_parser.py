"""Test plan: replace each `pytest.skip` with a real test. Add your own on top."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_parses_a_valid_line() -> None:
    pytest.skip(TODO)


@pytest.mark.parametrize(
    "line",
    ["", "garbage", "2026-13-40T00:00:00 INFO api: x", "2026-12-09T10:00:00 LOUD api: x"],
)
def test_malformed_line_returns_none(line: str) -> None:
    pytest.skip(TODO)


def test_message_may_contain_colons() -> None:
    pytest.skip(TODO)


def test_read_records_is_a_lazy_generator() -> None:
    pytest.skip(TODO)


def test_read_records_yields_none_for_bad_lines() -> None:
    pytest.skip(TODO)
