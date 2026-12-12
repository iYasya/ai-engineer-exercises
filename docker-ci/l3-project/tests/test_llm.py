"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_complete_returns_text_usage_latency_and_cost() -> None:
    pytest.skip(TODO)


def test_call_times_out_instead_of_hanging() -> None:
    pytest.skip(TODO)


def test_transient_errors_are_retried_then_raise_llm_unavailable() -> None:
    pytest.skip(TODO)


def test_metrics_record_latency_tokens_and_cost_for_success_and_failure() -> None:
    pytest.skip(TODO)


def test_metrics_and_logs_never_contain_prompt_text_or_api_key() -> None:
    pytest.skip(TODO)
