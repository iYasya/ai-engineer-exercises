"""Test plan: no arbitrary SQL through MCP."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_no_tool_accepts_sql_or_a_raw_query_parameter() -> None:
    """Walk every tool's `input_schema`: no property named like `sql`/`query_sql`/`statement`."""
    pytest.skip(TODO)


def test_injection_string_in_search_query_matches_nothing_and_changes_nothing() -> None:
    """`"'; DROP TABLE customers; --"` finds no rows and the table still exists."""
    pytest.skip(TODO)


def test_injection_in_customer_id_is_not_found_not_a_leak() -> None:
    """`"c1' OR '1'='1"` must not return Acme's row."""
    pytest.skip(TODO)


def test_like_wildcards_in_query_are_literal() -> None:
    pytest.skip(TODO)


def test_create_ticket_stores_injection_text_verbatim() -> None:
    pytest.skip(TODO)
