"""Test plan: the FastAPI endpoint. Each test is skipped until written. Use
`httpx2.AsyncClient(transport=httpx2.ASGITransport(app=app), base_url="http://test")` with
`InMemoryTraceStore` and a scripted `classify`; no model, no network."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_classify_returns_label_trace_id_and_variant() -> None:
    pytest.skip(TODO)


def test_classify_logs_the_trace_before_responding() -> None:
    pytest.skip(TODO)


def test_classify_uses_the_prompt_of_the_users_variant() -> None:
    pytest.skip(TODO)


def test_classify_error_is_502_and_logs_no_answer() -> None:
    pytest.skip(TODO)


def test_feedback_is_linked_to_the_trace_and_unknown_trace_is_404() -> None:
    pytest.skip(TODO)
