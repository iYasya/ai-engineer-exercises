"""Test plan for JSONL persistence."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_write_read_round_trip_keeps_provenance() -> None:
    pytest.skip(TODO)


def test_read_names_the_line_of_an_invalid_record() -> None:
    pytest.skip(TODO)


def test_write_is_atomic_when_serialisation_fails_midway() -> None:
    pytest.skip(TODO)
