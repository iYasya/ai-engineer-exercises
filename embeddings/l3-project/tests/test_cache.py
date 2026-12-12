"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_content_key_changes_with_text_model_or_dimensions() -> None:
    pytest.skip(TODO)


def test_stored_index_has_ids_model_and_dimensions() -> None:
    pytest.skip(TODO)


def test_rerun_with_no_changes_computes_nothing() -> None:
    pytest.skip(TODO)


def test_rerun_recomputes_only_new_and_changed_documents() -> None:
    pytest.skip(TODO)


def test_removed_documents_are_dropped_from_the_index() -> None:
    pytest.skip(TODO)


def test_changing_model_recomputes_everything() -> None:
    pytest.skip(TODO)


def test_duplicate_document_ids_are_rejected() -> None:
    pytest.skip(TODO)


def test_corrupt_index_with_mismatched_rows_raises() -> None:
    pytest.skip(TODO)
