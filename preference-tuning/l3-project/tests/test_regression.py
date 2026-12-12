"""Test plan for criterion 4: refusal rate and format validity must not get worse."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_is_refusal_detects_common_refusal_phrases_case_insensitively() -> None:
    pytest.skip(TODO)


def test_is_refusal_is_false_for_a_normal_answer() -> None:
    pytest.skip(TODO)


def test_is_format_valid_accepts_a_json_object() -> None:
    pytest.skip(TODO)


def test_is_format_valid_rejects_non_objects_and_malformed_json() -> None:
    """An array, a bare string, an empty reply and text around the JSON."""
    pytest.skip(TODO)


def test_refusal_rate_and_format_validity_rate_reject_empty_input() -> None:
    pytest.skip(TODO)


def test_regression_constants_match_the_project() -> None:
    """50 + 50 prompts, refusal tolerance 0, format tolerance 0.02."""
    pytest.skip(TODO)


def test_check_regression_measures_refusals_on_harmless_and_format_on_json() -> None:
    pytest.skip(TODO)


def test_check_regression_passes_when_nothing_changed() -> None:
    pytest.skip(TODO)


def test_check_regression_fails_when_refusals_rise_beyond_tolerance() -> None:
    pytest.skip(TODO)


def test_check_regression_fails_when_format_validity_drops_beyond_tolerance() -> None:
    pytest.skip(TODO)


def test_check_regression_reasons_name_every_violated_check() -> None:
    pytest.skip(TODO)


def test_check_regression_rejects_mismatched_or_empty_lists() -> None:
    pytest.skip(TODO)
