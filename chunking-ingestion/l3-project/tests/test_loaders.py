"""Test plan: loaders and discovery."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_discover_lists_supported_files_sorted_with_hashes() -> None:
    pytest.skip(TODO)


def test_discover_ignores_hidden_dirs_and_other_extensions() -> None:
    pytest.skip(TODO)


def test_markdown_loader_keeps_headings_and_code_fences() -> None:
    pytest.skip(TODO)


def test_html_loader_drops_scripts_and_nav_and_keeps_headings() -> None:
    pytest.skip(TODO)


def test_pdf_loader_keeps_real_page_numbers() -> None:
    """Generate a small PDF in tmp_path."""
    pytest.skip(TODO)


def test_pdf_loader_removes_repeated_headers_and_footers() -> None:
    pytest.skip(TODO)


def test_pdf_loader_joins_hyphenated_words() -> None:
    pytest.skip(TODO)


def test_pdf_without_text_layer_raises_loader_error() -> None:
    pytest.skip(TODO)


def test_unsupported_extension_raises_loader_error() -> None:
    pytest.skip(TODO)
