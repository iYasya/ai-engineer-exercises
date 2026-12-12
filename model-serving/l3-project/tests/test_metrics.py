"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_parses_running_waiting_and_kv_cache() -> None:
    pytest.skip(TODO)


def test_sums_labelled_series() -> None:
    pytest.skip(TODO)


def test_missing_metric_is_none() -> None:
    pytest.skip(TODO)


def test_malformed_input_raises() -> None:
    pytest.skip(TODO)
