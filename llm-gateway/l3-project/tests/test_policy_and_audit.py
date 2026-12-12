"""Test plan: access policy, audit log and usage report."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_allowed_model_passes() -> None:
    pytest.skip(TODO)


def test_forbidden_model_gets_403_naming_allowed_models() -> None:
    pytest.skip(TODO)


def test_forbidden_request_is_audited_with_status_forbidden() -> None:
    pytest.skip(TODO)


def test_audit_record_has_key_team_model_tokens_cost_status() -> None:
    pytest.skip(TODO)


def test_audit_record_contains_no_prompt_or_completion_text() -> None:
    pytest.skip(TODO)


def test_exactly_one_audit_record_per_request_for_every_outcome() -> None:
    pytest.skip(TODO)


def test_usage_report_aggregates_per_key_sorted_by_cost() -> None:
    pytest.skip(TODO)


def test_usage_report_counts_rejected_requests_without_cost() -> None:
    pytest.skip(TODO)


def test_overhead_percentile_ignores_non_ok_records_and_raises_on_empty() -> None:
    pytest.skip(TODO)
