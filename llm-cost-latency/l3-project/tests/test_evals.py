"""Test plan: routing-quality evals. The `live` test calls the real API: `uv run pytest -m live`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_load_eval_set_reads_jsonl_and_skips_blank_lines() -> None:
    pytest.skip(TODO)


def test_load_eval_set_reports_line_number_on_bad_json() -> None:
    pytest.skip(TODO)


def test_load_eval_set_rejects_duplicate_ids() -> None:
    pytest.skip(TODO)


def test_is_correct_compares_data_with_expected() -> None:
    pytest.skip(TODO)


def test_eval_report_computes_accuracies_and_escalation_rate() -> None:
    pytest.skip(TODO)


def test_eval_counts_a_raising_callable_as_incorrect() -> None:
    pytest.skip(TODO)


def test_eval_compares_routed_cost_with_large_only_cost() -> None:
    pytest.skip(TODO)


def test_routed_accuracy_not_worse_than_large_only_minus_tolerance() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_live_routing_eval_on_eval_set() -> None:
    pytest.skip(TODO)
