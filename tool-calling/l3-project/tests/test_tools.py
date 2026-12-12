"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_definitions_cover_all_five_tools_with_schemas() -> None:
    pytest.skip(TODO)


def test_invalid_args_return_error_result_without_running_tool() -> None:
    pytest.skip(TODO)


def test_unknown_tool_returns_error_result() -> None:
    pytest.skip(TODO)


def test_agent_cannot_read_other_customers_orders() -> None:
    pytest.skip(TODO)


def test_customer_id_from_model_args_cannot_bypass_access_check() -> None:
    pytest.skip(TODO)


def test_repeated_ticket_with_same_key_creates_no_duplicate() -> None:
    pytest.skip(TODO)


def test_same_key_with_other_args_is_rejected() -> None:
    pytest.skip(TODO)


def test_read_tool_retries_on_timeout() -> None:
    """Use `crm.latency` above the tool's 2 s timeout, or `crm.fail_next(n)`: 3 attempts."""
    pytest.skip(TODO)


def test_write_tool_retry_reuses_its_idempotency_key() -> None:
    """Use `crm.lose_next_responses(1)`: the retry must not create a second ticket."""
    pytest.skip(TODO)


def test_every_call_is_logged_with_duration_and_outcome() -> None:
    """The log holds name, arguments, duration and result."""
    pytest.skip(TODO)
