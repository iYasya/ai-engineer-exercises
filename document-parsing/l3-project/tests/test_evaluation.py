"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_load_eval_set_rejects_fewer_than_30_pages() -> None:
    pytest.skip(TODO)


def test_load_eval_set_rejects_page_without_ground_truth() -> None:
    pytest.skip(TODO)


def test_report_passes_when_all_metrics_within_thresholds() -> None:
    pytest.skip(TODO)


def test_report_fails_when_any_metric_misses() -> None:
    pytest.skip(TODO)


def test_run_eval_aggregates_the_three_metrics_with_fake_engines() -> None:
    pytest.skip(TODO)


def test_run_eval_reports_metrics_per_route() -> None:
    """Fake engines over pages of all three routes: one row per route with its page count, CER,
    table cell accuracy and reading-order errors."""
    pytest.skip(TODO)


def test_report_table_has_the_five_columns() -> None:
    """`to_table()` shows route, pages, CER, table cell accuracy, reading-order errors."""
    pytest.skip(TODO)


def test_thresholds_are_read_from_the_config_file() -> None:
    """`load_thresholds` reads a TOML file like `eval/thresholds.toml`; a missing key raises."""
    pytest.skip(TODO)


def test_eval_set_pages_name_their_origin() -> None:
    """Every page of `eval/manifest.json` says where it comes from (arXiv, Internet Archive,
    financial report)."""
    pytest.skip(TODO)


def test_main_returns_one_when_thresholds_missed() -> None:
    pytest.skip(TODO)


def test_main_returns_zero_when_thresholds_met() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_real_eval_set_meets_thresholds() -> None:
    """Runs the real parsers over `eval/manifest.json`; this is the scheduled CI job. Vision
    calls are paid, so it is not run on every push."""
    pytest.skip(TODO)


@pytest.mark.live
def test_vision_parser_follows_schema_on_a_real_page() -> None:
    """Calls the real Anthropic API."""
    pytest.skip(TODO)
