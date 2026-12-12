"""Test plan: gateway with quotas, routing, fallback. Replace each `pytest.skip`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_success_returns_text_model_and_usage() -> None:
    pytest.skip(TODO)


def test_quota_exceeded_makes_no_llm_call() -> None:
    pytest.skip(TODO)


def test_retryable_error_falls_back_to_next_model_and_flags_result() -> None:
    pytest.skip(TODO)


def test_non_retryable_error_is_raised_without_fallback() -> None:
    pytest.skip(TODO)


def test_all_models_failing_raises_all_models_failed() -> None:
    pytest.skip(TODO)


def test_actual_usage_is_settled_against_the_tenant_quota() -> None:
    pytest.skip(TODO)


def test_failed_call_does_not_consume_quota() -> None:
    pytest.skip(TODO)


def test_max_tokens_is_capped_by_plan() -> None:
    pytest.skip(TODO)


def test_two_tenants_get_independent_routes_for_the_same_prompt() -> None:
    pytest.skip(TODO)
