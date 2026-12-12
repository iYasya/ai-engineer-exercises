"""Test plan: `InferenceHandler` with `store` and `llm`; the wire test needs generated stubs."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_get_document_returns_the_document() -> None:
    pytest.skip(TODO)


def test_classify_returns_a_label() -> None:
    pytest.skip(TODO)


def test_summarize_streams_every_token_in_order() -> None:
    pytest.skip(TODO)


def test_unknown_document_maps_to_not_found() -> None:
    pytest.skip(TODO)


@pytest.mark.parametrize("case", ["invalid_argument", "resource_exhausted", "unavailable"])
def test_domain_errors_map_to_status_codes(case: str) -> None:
    pytest.skip(TODO)


def test_client_cancel_stops_the_llm_call() -> None:
    """Cancel the consumer mid-stream; assert `llm.cancelled`."""
    pytest.skip(TODO)


def test_expired_deadline_stops_the_stream() -> None:
    pytest.skip(TODO)


def test_interceptor_rejects_missing_or_wrong_token() -> None:
    pytest.skip(TODO)


def test_proto_reserves_removed_field_numbers() -> None:
    """Read `proto/.../inference.proto` and assert the removed field is `reserved`."""
    pytest.skip(TODO)


def test_summarize_over_a_real_channel() -> None:
    """Generate stubs into `gen/` first; start `serve` on a free port and call `InferenceClient`."""
    pytest.skip(TODO)
