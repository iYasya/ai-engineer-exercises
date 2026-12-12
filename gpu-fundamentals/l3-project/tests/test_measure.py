"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_compare_gap_is_signed_and_relative() -> None:
    pytest.skip(TODO)


def test_compare_rejects_non_positive_measurement() -> None:
    pytest.skip(TODO)


@pytest.mark.gpu
def test_forecast_within_tolerance_of_measured_for_two_models() -> None:
    """Needs a GPU and the `measure` extra; explain any gap in the README."""
    pytest.skip(TODO)
