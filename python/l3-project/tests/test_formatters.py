"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_json_output_round_trips() -> None:
    pytest.skip(TODO)


def test_csv_output_has_header_and_rows() -> None:
    pytest.skip(TODO)


def test_every_formatter_satisfies_the_protocol() -> None:
    pytest.skip(TODO)
