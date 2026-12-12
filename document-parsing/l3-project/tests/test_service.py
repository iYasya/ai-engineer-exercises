"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_dispatches_by_extension_pdf_docx_html() -> None:
    pytest.skip(TODO)


def test_unknown_extension_gives_unsupported_status() -> None:
    pytest.skip(TODO)


def test_corrupted_file_gets_corrupted_status_and_message() -> None:
    """A truncated PDF and a broken DOCX."""
    pytest.skip(TODO)


def test_password_protected_file_gets_its_own_status() -> None:
    pytest.skip(TODO)


def test_batch_continues_after_a_bad_file() -> None:
    """Batch of ok, corrupted, locked, ok: both good files convert."""
    pytest.skip(TODO)


def test_batch_results_keep_input_order() -> None:
    pytest.skip(TODO)


def test_successful_result_has_no_error_message() -> None:
    pytest.skip(TODO)


def test_bug_in_engine_is_not_swallowed_as_a_status() -> None:
    """Put a page in a fake's `buggy` set: `RuntimeError` reaches the caller."""
    pytest.skip(TODO)
