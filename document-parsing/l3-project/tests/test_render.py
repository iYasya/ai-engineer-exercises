"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_markdown_headings_use_hash_levels() -> None:
    pytest.skip(TODO)


def test_markdown_table_is_gfm_with_header_row() -> None:
    pytest.skip(TODO)


def test_markdown_escapes_pipes_and_newlines_in_cells() -> None:
    pytest.skip(TODO)


def test_markdown_empty_document_is_empty_string() -> None:
    pytest.skip(TODO)


def test_json_keeps_page_number_for_every_block() -> None:
    pytest.skip(TODO)


def test_json_round_trips_through_model_validate_json() -> None:
    pytest.skip(TODO)


def test_json_includes_page_routes() -> None:
    pytest.skip(TODO)
