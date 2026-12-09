"""Test plan: services with autospecced repositories (`assert_called_once_with`, `AsyncMock`)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_register_hashes_password_before_saving() -> None:
    pytest.skip(TODO)


def test_register_duplicate_email_raises() -> None:
    pytest.skip(TODO)


def test_login_unknown_email_and_wrong_password_raise_the_same_error() -> None:
    pytest.skip(TODO)


def test_upload_over_limit_raises_and_stores_nothing() -> None:
    pytest.skip(TODO)


def test_upload_saves_bytes_under_generated_key() -> None:
    pytest.skip(TODO)


def test_get_owned_hides_other_users_document() -> None:
    pytest.skip(TODO)


def test_delete_removes_file_and_row() -> None:
    pytest.skip(TODO)


def test_process_document_marks_failed_when_storage_raises() -> None:
    pytest.skip(TODO)
