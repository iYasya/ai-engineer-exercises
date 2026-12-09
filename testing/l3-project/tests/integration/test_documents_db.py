"""Test plan: real PostgreSQL, real SQL, rollback after each test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_register_login_and_me_flow() -> None:
    pytest.skip(TODO)


def test_duplicate_email_hits_the_unique_constraint() -> None:
    pytest.skip(TODO)


def test_upload_then_list_get_patch_delete() -> None:
    pytest.skip(TODO)


def test_list_pagination_and_total() -> None:
    pytest.skip(TODO)


def test_other_users_document_is_404() -> None:
    pytest.skip(TODO)


def test_deleting_user_cascades_documents() -> None:
    pytest.skip(TODO)


def test_each_test_starts_with_an_empty_database() -> None:
    pytest.skip(TODO)
