"""Test plan: small-first routing with escalation. Use a scripted fake `ExtractionFeature`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_valid_small_answer_uses_only_the_small_model() -> None:
    pytest.skip(TODO)


def test_validation_failure_escalates_to_large_once() -> None:
    pytest.skip(TODO)


def test_both_models_failing_raises_validation_failed() -> None:
    pytest.skip(TODO)


def test_escalated_call_is_recorded_with_escalated_flag_and_both_costs() -> None:
    pytest.skip(TODO)


def test_api_errors_are_not_escalated() -> None:
    pytest.skip(TODO)


def test_model_ids_come_from_config_not_constants() -> None:
    pytest.skip(TODO)


def test_result_reports_the_model_that_produced_the_answer() -> None:
    pytest.skip(TODO)
