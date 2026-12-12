"""Test plan: routing-quality evals. The `live` test calls the real API: `uv run pytest -m live`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_eval_set_has_at_least_50_rows() -> None:
    """`eval/routing.jsonl` loads through `load_eval_set` and has 50 or more cases."""
    pytest.skip(TODO)


def test_format_routing_report_has_a_row_per_strategy() -> None:
    """`strategy | accuracy | cost_usd | escalation_rate`: small-only, large-only, routed."""
    pytest.skip(TODO)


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
    """Fake callables with known accuracies: routed >= large-only - `ROUTING_ACCURACY_TOLERANCE`
    (0.02, i.e. 2 points) passes; one case worse than that fails."""
    pytest.skip(TODO)


@pytest.mark.live
def test_live_routing_eval_on_eval_set() -> None:
    pytest.skip(TODO)
