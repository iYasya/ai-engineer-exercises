"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_prints_json_by_default() -> None:
    pytest.skip(TODO)


def test_format_csv_and_output_file() -> None:
    pytest.skip(TODO)


def test_missing_file_returns_1_with_message_on_stderr() -> None:
    pytest.skip(TODO)


def test_unknown_format_returns_2() -> None:
    pytest.skip(TODO)
