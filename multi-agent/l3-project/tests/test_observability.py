"""Test plan: execution trace and human approval (criterion 5)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_trace_is_a_tree_following_parent_keys() -> None:
    pytest.skip(TODO)


def test_trace_totals_equal_sum_of_nodes() -> None:
    pytest.skip(TODO)


def test_trace_has_tool_calls_tokens_and_cost_per_agent() -> None:
    pytest.skip(TODO)


def test_trace_of_partial_run_is_complete_up_to_the_stop() -> None:
    pytest.skip(TODO)


def test_trace_with_missing_parent_raises_value_error() -> None:
    pytest.skip(TODO)


def test_render_tree_shows_one_line_per_agent_and_nested_tool_calls() -> None:
    pytest.skip(TODO)


def test_report_is_sent_only_after_approval() -> None:
    pytest.skip(TODO)


def test_rejection_sends_nothing_and_ends_rejected() -> None:
    pytest.skip(TODO)


def test_trace_records_who_approved() -> None:
    pytest.skip(TODO)
