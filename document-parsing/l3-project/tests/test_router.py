"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_text_page_routes_to_fast() -> None:
    pytest.skip(TODO)


def test_scan_page_routes_to_ocr() -> None:
    pytest.skip(TODO)


def test_hard_page_routes_to_vision() -> None:
    pytest.skip(TODO)


def test_scan_with_hidden_text_layer_decision_is_deliberate() -> None:
    """A full-page image plus a few garbage characters: pick a rule and pin it."""
    pytest.skip(TODO)


def test_multi_column_page_routes_to_vision() -> None:
    pytest.skip(TODO)


def test_reason_mentions_the_signal_that_decided() -> None:
    pytest.skip(TODO)


def test_thresholds_come_from_routing_config() -> None:
    pytest.skip(TODO)


def test_profile_page_on_digital_pdf_has_text_and_no_image() -> None:
    """Use the `digital_pdf` fixture."""
    pytest.skip(TODO)


def test_profile_page_on_scanned_pdf_has_image_coverage() -> None:
    """Use the `scanned_pdf` fixture."""
    pytest.skip(TODO)


def test_profile_page_out_of_range_raises_index_error() -> None:
    pytest.skip(TODO)


def test_every_page_logs_exactly_one_route_record() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_tesseract_engine_recognises_a_rendered_page() -> None:
    """Needs the Tesseract binary and the `heavy` extra."""
    pytest.skip(TODO)
