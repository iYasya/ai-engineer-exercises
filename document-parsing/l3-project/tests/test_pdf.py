"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_mixed_pdf_sends_each_page_to_its_route() -> None:
    """Use `mixed_pdf` and check which fake was called for which page."""
    pytest.skip(TODO)


def test_every_block_carries_its_page_number() -> None:
    pytest.skip(TODO)


def test_routes_returned_match_pages_and_engines_called() -> None:
    pytest.skip(TODO)


def test_headings_and_tables_survive_in_blocks() -> None:
    pytest.skip(TODO)


def test_failing_page_engine_does_not_lose_other_pages() -> None:
    """Put a page in a fake's `failing` set; its route carries the error."""
    pytest.skip(TODO)


def test_password_protected_pdf_raises_password_error() -> None:
    """Use `password_pdf`."""
    pytest.skip(TODO)


def test_corrupted_pdf_raises_corrupted_error() -> None:
    """Use `corrupted_pdf`."""
    pytest.skip(TODO)


def test_blank_page_gives_a_route_and_no_blocks() -> None:
    """PyMuPDF cannot save a zero-page PDF, so use one blank page."""
    pytest.skip(TODO)


def test_engine_bug_propagates_out_of_convert_pdf() -> None:
    pytest.skip(TODO)
