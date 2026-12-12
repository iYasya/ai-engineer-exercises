"""Test plan: `Extractor` with `mock_client`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_returns_parsed_data_usage_and_cost() -> None:
    pytest.skip(TODO)


def test_empty_or_too_long_text_raises_without_calling_model() -> None:
    pytest.skip(TODO)


def test_business_rule_violation_triggers_repair_then_succeeds() -> None:
    pytest.skip(TODO)


def test_gives_up_after_max_repairs() -> None:
    pytest.skip(TODO)


def test_usage_adds_up_over_repairs() -> None:
    pytest.skip(TODO)


def test_missing_date_and_organisation_come_back_null_with_flag() -> None:
    """Documents without a date or organisation: the field is null and flagged uncertain."""
    pytest.skip(TODO)


def test_stream_yields_partial_json_then_the_result() -> None:
    pytest.skip(TODO)
