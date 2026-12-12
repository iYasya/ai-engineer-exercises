"""Test plan: hashing and the sync plan (criterion 2, pure part)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_content_hash_is_stable_and_changes_with_bytes() -> None:
    pytest.skip(TODO)


def test_plan_new_document_goes_to_index() -> None:
    pytest.skip(TODO)


def test_plan_unchanged_indexed_document_is_skipped() -> None:
    pytest.skip(TODO)


def test_plan_changed_hash_goes_to_index() -> None:
    pytest.skip(TODO)


def test_plan_failed_document_is_retried_even_if_hash_is_same() -> None:
    pytest.skip(TODO)


def test_plan_missing_source_goes_to_delete() -> None:
    pytest.skip(TODO)
