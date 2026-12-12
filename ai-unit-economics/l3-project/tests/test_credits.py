"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_credits_cover_cost_at_target_margin() -> None:
    pytest.skip(TODO)


def test_credits_round_up_to_whole_number() -> None:
    pytest.skip(TODO)


def test_invalid_price_or_margin_raises_value_error() -> None:
    pytest.skip(TODO)


def test_credit_price_reaches_target_margin_for_every_feature() -> None:
    pytest.skip(TODO)


def test_unmapped_feature_raises_error() -> None:
    pytest.skip(TODO)


def test_report_usage_sends_credits_to_sink() -> None:
    pytest.skip(TODO)


def test_retry_of_same_task_does_not_double_bill() -> None:
    pytest.skip(TODO)


def test_stripe_sink_rejects_a_live_mode_key() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_live_usage_reaches_stripe_meter_in_test_mode() -> None:
    """`StripeMeterSink` with STRIPE_API_KEY (sk_test_...); a repeated identifier is dropped."""
    pytest.skip(TODO)
