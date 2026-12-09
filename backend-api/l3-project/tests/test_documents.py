"""Test plan: replace each `pytest.skip` with a real test (use the `client` fixture)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_upload_stores_file_and_metadata() -> None:
    pytest.skip(TODO)


def test_upload_over_limit_returns_413() -> None:
    pytest.skip(TODO)


def test_upload_schedules_processing_and_status_becomes_processed() -> None:
    pytest.skip(TODO)


def test_list_returns_only_own_documents_paginated() -> None:
    pytest.skip(TODO)


def test_get_other_users_document_returns_404() -> None:
    pytest.skip(TODO)


def test_patch_updates_only_set_fields() -> None:
    pytest.skip(TODO)


def test_delete_removes_row_and_file() -> None:
    pytest.skip(TODO)


def test_endpoints_require_auth() -> None:
    pytest.skip(TODO)
