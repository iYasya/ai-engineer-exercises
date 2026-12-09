"""Test plan: errors, logging, request id, OpenAPI."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_unhandled_exception_returns_500_without_internals() -> None:
    pytest.skip(TODO)


def test_response_echoes_incoming_request_id_or_generates_one() -> None:
    pytest.skip(TODO)


def test_request_log_line_is_json_with_request_id() -> None:
    pytest.skip(TODO)


def test_openapi_lists_error_responses_and_tags() -> None:
    pytest.skip(TODO)


def test_settings_read_from_environment() -> None:
    pytest.skip(TODO)
