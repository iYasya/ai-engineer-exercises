"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_schema_flags_null_rate_above_limit() -> None:
    pytest.skip(TODO)


def test_schema_flags_out_of_range_values() -> None:
    pytest.skip(TODO)


def test_schema_flags_unknown_category() -> None:
    pytest.skip(TODO)


def test_check_batch_reports_all_failures_without_raising() -> None:
    pytest.skip(TODO)


def test_broken_batch_stops_scoring_job() -> None:
    pytest.skip(TODO)


def test_clean_batch_passes() -> None:
    pytest.skip(TODO)
