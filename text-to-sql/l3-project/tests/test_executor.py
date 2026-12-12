"""Executor behaviour against a real PostgreSQL database under the read-only role."""

from __future__ import annotations

import pytest

TODO = "not written yet"

pytestmark = pytest.mark.integration


def test_select_returns_columns_and_rows() -> None:
    pytest.skip(TODO)


def test_insert_fails_under_read_only_role() -> None:
    pytest.skip(TODO)


def test_pg_sleep_hits_statement_timeout() -> None:
    pytest.skip(TODO)


def test_guard_violation_never_reaches_database() -> None:
    pytest.skip(TODO)


def test_rows_capped_and_truncated_flag_set() -> None:
    pytest.skip(TODO)


def test_transaction_is_rolled_back_after_run() -> None:
    pytest.skip(TODO)


def test_database_error_text_is_exposed_for_self_correction() -> None:
    pytest.skip(TODO)
