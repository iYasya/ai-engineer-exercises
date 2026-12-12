"""Test plan: tracing API to LLM to store. Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_child_span_gets_parent_id_and_shared_trace_id() -> None:
    pytest.skip(TODO)


def test_spans_carry_tenant_id() -> None:
    pytest.skip(TODO)


def test_exception_in_span_records_error_and_reraises() -> None:
    pytest.skip(TODO)


def test_inject_extract_carries_trace_across_the_queue() -> None:
    pytest.skip(TODO)


def test_one_ask_request_produces_api_gateway_llm_and_vector_spans() -> None:
    pytest.skip(TODO)
