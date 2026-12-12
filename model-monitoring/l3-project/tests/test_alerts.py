"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_rule_fires_after_three_consecutive_days_above_threshold() -> None:
    pytest.skip(TODO)


def test_gap_in_days_breaks_streak() -> None:
    pytest.skip(TODO)


def test_two_days_do_not_fire() -> None:
    pytest.skip(TODO)


def test_alert_sent_to_webhook_and_saved() -> None:
    pytest.skip(TODO)


def test_same_day_rerun_does_not_resend_alert() -> None:
    pytest.skip(TODO)


def test_webhook_failure_keeps_alert_and_still_triggers_retrain() -> None:
    pytest.skip(TODO)


def test_retrain_triggered_once_per_model_version() -> None:
    pytest.skip(TODO)


def test_http_webhook_maps_non_2xx_to_webhook_error() -> None:
    """Patch `urllib.request.urlopen`; no real request."""
    pytest.skip(TODO)
