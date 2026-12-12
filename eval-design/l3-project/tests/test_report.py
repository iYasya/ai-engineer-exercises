"""Test plan: metric report with per-tag CIs. Each test is skipped until written."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_score_run_returns_one_score_per_case_in_golden_order() -> None:
    pytest.skip(TODO)


def test_score_run_rejects_dataset_version_mismatch() -> None:
    pytest.skip(TODO)


def test_score_run_rejects_missing_prediction() -> None:
    pytest.skip(TODO)


def test_report_has_overall_row_per_metric() -> None:
    pytest.skip(TODO)


def test_report_has_row_per_tag_value_for_segment_difficulty_and_source() -> None:
    pytest.skip(TODO)


def test_report_intervals_are_95_percent_bootstrap() -> None:
    pytest.skip(TODO)


def test_small_slice_reports_its_n() -> None:
    pytest.skip(TODO)


def test_render_is_deterministic() -> None:
    pytest.skip(TODO)


def test_cli_prints_report_and_returns_zero() -> None:
    pytest.skip(TODO)


def test_cli_returns_two_on_missing_file() -> None:
    pytest.skip(TODO)
