"""Test plan: replace each `pytest.skip` with a real test (in-memory `mcp_client`)."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_tools_list_has_the_five_tools_with_input_and_output_schemas() -> None:
    pytest.skip(TODO)


def test_tools_list_order_is_deterministic() -> None:
    pytest.skip(TODO)


def test_search_customers_returns_structured_content_matching_output_schema() -> None:
    pytest.skip(TODO)


def test_search_customers_truncates_at_limit_and_flags_it() -> None:
    pytest.skip(TODO)


def test_get_customer_and_get_orders_happy_path() -> None:
    pytest.skip(TODO)


def test_get_orders_status_filter() -> None:
    pytest.skip(TODO)


def test_create_ticket_then_update_ticket() -> None:
    pytest.skip(TODO)


def test_get_customer_unknown_id_is_is_error_result_not_protocol_error() -> None:
    """Assert `result.is_error` and a readable message; no `MCPError` is raised."""
    pytest.skip(TODO)


def test_invalid_arguments_are_rejected_for_every_tool() -> None:
    """Wrong type, missing field, bad enum value: parametrize over all five tools."""
    pytest.skip(TODO)


def test_update_ticket_without_changes_is_is_error_result() -> None:
    pytest.skip(TODO)


def test_unknown_tool_name_returns_is_error_result() -> None:
    """mcp 2.3 answers an unknown tool with an `is_error` result, not a JSON-RPC error (the spec
    allows either). Pin the behaviour so an SDK upgrade that changes it is noticed."""
    pytest.skip(TODO)


def test_tool_error_message_contains_no_stack_trace() -> None:
    pytest.skip(TODO)
