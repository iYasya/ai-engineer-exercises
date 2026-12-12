"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_docx_headings_keep_levels() -> None:
    pytest.skip(TODO)


def test_docx_tables_become_table_blocks_with_rows() -> None:
    pytest.skip(TODO)


def test_docx_list_items_are_list_blocks() -> None:
    pytest.skip(TODO)


def test_html_drops_navigation_and_footer() -> None:
    pytest.skip(TODO)


def test_html_headings_levels_and_tables() -> None:
    pytest.skip(TODO)


def test_html_blocks_have_page_one() -> None:
    pytest.skip(TODO)


def test_corrupted_docx_raises_corrupted_document_error() -> None:
    """Write random bytes to a `.docx` file."""
    pytest.skip(TODO)
