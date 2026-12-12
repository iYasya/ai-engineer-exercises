"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_data_drift_scenario_fires_alert_and_requests_retraining() -> None:
    pytest.skip(TODO)


def test_concept_drift_missed_by_input_drift_but_caught_by_labelled_metric() -> None:
    pytest.skip(TODO)
