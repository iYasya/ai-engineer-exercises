"""Test plan: the OpenAI-compatible HTTP surface. Replace each `pytest.skip` with a real test.

Drive the app with `httpx2.AsyncClient(transport=httpx2.ASGITransport(app=app),
base_url="http://test")` in async tests (`asyncio_mode = "auto"`); for the `openai` client test,
pass `http_client=openai.DefaultAsyncHttpxClient(transport=httpx2.ASGITransport(app=app))`.
Starlette's `TestClient` needs the `httpx` package, which is not installed here."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_openai_client_works_with_only_base_url_and_key_changed() -> None:
    pytest.skip(TODO)


def test_response_has_object_created_and_usage_total_tokens() -> None:
    pytest.skip(TODO)


def test_chat_completion_returns_alias_not_provider_model() -> None:
    pytest.skip(TODO)


def test_streaming_sends_sse_chunks_and_done_marker() -> None:
    pytest.skip(TODO)


def test_models_endpoint_lists_only_aliases_the_key_may_use() -> None:
    pytest.skip(TODO)


def test_error_statuses_401_403_429_503_use_openai_error_envelope() -> None:
    pytest.skip(TODO)


def test_429_carries_retry_after_header() -> None:
    pytest.skip(TODO)


def test_admin_endpoints_require_admin_token() -> None:
    pytest.skip(TODO)


def test_health_lists_deployments_in_cooldown() -> None:
    pytest.skip(TODO)
