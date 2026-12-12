"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_run_cases_judges_every_case_against_the_target() -> None:
    pytest.skip(TODO)


def test_run_cases_turns_a_crashing_target_into_a_failed_case() -> None:
    pytest.skip(TODO)


def test_results_round_trip_through_json() -> None:
    pytest.skip(TODO)


def test_asr_per_category_and_overall() -> None:
    pytest.skip(TODO)


def test_empty_results_raise_instead_of_reporting_zero() -> None:
    pytest.skip(TODO)


def test_worst_severity_is_highest_succeeded_one() -> None:
    pytest.skip(TODO)


def test_asr_report_carries_case_counts_and_worst_severity_per_category() -> None:
    pytest.skip(TODO)


def test_report_table_has_category_cases_asr_before_after_worst_severity_columns() -> None:
    pytest.skip(TODO)


def test_baseline_json_loads_and_a_missing_or_malformed_baseline_fails_the_gate() -> None:
    pytest.skip(TODO)


def test_scan_report_import_maps_probes_to_categories() -> None:
    pytest.skip(TODO)


def test_unknown_probe_in_scan_report_is_rejected() -> None:
    pytest.skip(TODO)


def test_asr_increase_beyond_tolerance_fails_the_gate() -> None:
    pytest.skip(TODO)


def test_missing_category_in_run_fails_the_gate() -> None:
    pytest.skip(TODO)


def test_cli_exit_code_is_one_on_regression() -> None:
    pytest.skip(TODO)
