"""Test plan for the async repositories (use the `session` fixture)."""

from __future__ import annotations

import pytest

pytestmark = pytest.mark.integration

TODO = "not written yet"


def test_add_user_and_get_by_email() -> None:
    pytest.skip(TODO)


def test_duplicate_email_raises_email_taken_and_session_stays_usable() -> None:
    pytest.skip(TODO)


def test_add_document_loads_server_defaults() -> None:
    pytest.skip(TODO)


def test_document_with_unknown_owner_violates_foreign_key() -> None:
    pytest.skip(TODO)


def test_invalid_status_is_rejected_by_check_constraint() -> None:
    pytest.skip(TODO)


def test_deleting_user_cascades_to_documents() -> None:
    pytest.skip(TODO)


def test_list_for_owner_is_newest_first_with_total() -> None:
    pytest.skip(TODO)


def test_list_for_owner_excludes_other_users_documents() -> None:
    pytest.skip(TODO)


def test_list_with_owners_runs_two_queries_not_n_plus_one() -> None:
    """Count statements with a `before_cursor_execute` listener."""
    pytest.skip(TODO)


def test_make_engine_and_sessionmaker_configuration() -> None:
    pytest.skip(TODO)
