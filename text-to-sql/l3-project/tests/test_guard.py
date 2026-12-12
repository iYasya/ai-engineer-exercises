"""Pure unit tests, no database. Ten attacking queries: writes, multi-statement, off-list tables."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_plain_select_passes_and_returns_tables() -> None:
    pytest.skip(TODO)


def test_missing_limit_is_added() -> None:
    pytest.skip(TODO)


def test_existing_limit_kept_and_oversized_limit_lowered() -> None:
    pytest.skip(TODO)


def test_multi_statement_rejected() -> None:
    pytest.skip(TODO)


def test_delete_inside_cte_rejected() -> None:
    pytest.skip(TODO)


def test_insert_update_delete_drop_rejected() -> None:
    pytest.skip(TODO)


def test_select_into_rejected() -> None:
    pytest.skip(TODO)


def test_copy_and_set_rejected() -> None:
    pytest.skip(TODO)


def test_select_for_update_rejected() -> None:
    pytest.skip(TODO)


def test_table_outside_allow_list_rejected() -> None:
    pytest.skip(TODO)


def test_system_catalogs_rejected() -> None:
    pytest.skip(TODO)


def test_schema_qualified_and_quoted_names_cannot_bypass_allow_list() -> None:
    pytest.skip(TODO)


def test_table_in_subquery_or_union_checked() -> None:
    pytest.skip(TODO)


def test_cte_name_is_not_treated_as_a_table() -> None:
    pytest.skip(TODO)


def test_dangerous_functions_rejected() -> None:
    pytest.skip(TODO)


def test_comment_tricks_do_not_hide_a_second_statement() -> None:
    pytest.skip(TODO)


def test_empty_and_unparseable_input_rejected() -> None:
    pytest.skip(TODO)
