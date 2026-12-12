"""Test plan: the HTTP layer with a mocked extractor and a fake store."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_extract_returns_data_and_cost() -> None:
    pytest.skip(TODO)


def test_invalid_document_returns_422_error_response() -> None:
    pytest.skip(TODO)


def test_extraction_failure_returns_502_not_500() -> None:
    pytest.skip(TODO)


def test_every_request_is_recorded_including_failures() -> None:
    pytest.skip(TODO)


def test_stream_sends_partial_events_and_final_result() -> None:
    pytest.skip(TODO)


def test_stream_validates_and_stores_only_the_completed_object() -> None:
    pytest.skip(TODO)
