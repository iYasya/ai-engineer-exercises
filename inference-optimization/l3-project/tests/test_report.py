"""Test plan: report and regression gate."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_best_config_is_highest_goodput_with_cost_as_tiebreak() -> None:
    pytest.skip(TODO)


def test_best_config_rejects_empty_input() -> None:
    pytest.skip(TODO)


def test_table_shows_change_against_baseline() -> None:
    """Check the columns `config, throughput, goodput, p95 TTFT, p95 ITL, $ per 1M output
    tokens`."""
    pytest.skip(TODO)


def test_regression_passes_when_within_thresholds() -> None:
    pytest.skip(TODO)


def test_regression_names_each_breached_metric() -> None:
    pytest.skip(TODO)


def test_regression_at_exact_limit_passes() -> None:
    pytest.skip(TODO)


def test_load_spec_rejects_bad_json_with_value_error() -> None:
    pytest.skip(TODO)


def test_run_regression_against_fake_engine_reports_breaches() -> None:
    """Use `FakeEngine` with tight thresholds."""
    pytest.skip(TODO)


def test_cli_exits_non_zero_when_thresholds_are_breached() -> None:
    """Monkeypatch the client `main` builds, or test `main` with a bad spec (exit 2)."""
    pytest.skip(TODO)
