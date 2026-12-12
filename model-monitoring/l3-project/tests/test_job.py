"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_job_stops_on_failed_quality_check_before_drift() -> None:
    pytest.skip(TODO)


def test_job_stores_drift_quality_and_performance() -> None:
    pytest.skip(TODO)


def test_job_rerun_same_day_is_idempotent() -> None:
    pytest.skip(TODO)


def test_job_computes_drift_only_for_top_features() -> None:
    pytest.skip(TODO)


def test_job_handles_empty_window() -> None:
    pytest.skip(TODO)


def test_job_keeps_model_versions_separate() -> None:
    pytest.skip(TODO)


def test_main_exits_2_when_environment_is_missing() -> None:
    pytest.skip(TODO)


def test_load_job_config_reads_specs_and_importances_and_rejects_unknown_keys() -> None:
    pytest.skip(TODO)


def test_job_computes_psi_and_ks_for_top_5_features_by_default() -> None:
    pytest.skip(TODO)


def test_job_weekly_metrics_use_threshold_0_5_on_labelled_rows() -> None:
    pytest.skip(TODO)
