"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_five_day_scenario_with_drift_from_day_3_sends_exactly_one_alert_and_one_retrain() -> None:
    pytest.skip(TODO)


def test_concept_drift_missed_by_input_drift_but_caught_by_labelled_metric() -> None:
    """Part of criterion (4): the second run of `run_drift_scenario`."""
    pytest.skip(TODO)
