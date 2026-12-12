"""Test plan: replace each `pytest.skip` with a real test.

Drive `create_app(...)` with `httpx2.AsyncClient(transport=httpx2.ASGITransport(app=app))` under
`@pytest.mark.anyio`; Starlette's `TestClient` needs `httpx`, which is not installed.
"""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_classify_returns_label_and_probability_per_text() -> None:
    pytest.skip(TODO)


def test_classify_includes_pinned_model_revision() -> None:
    pytest.skip(TODO)


def test_classify_batch_uses_single_backend_call() -> None:
    pytest.skip(TODO)


def test_classify_rejects_empty_batch_with_422() -> None:
    pytest.skip(TODO)


def test_classify_rejects_oversized_batch_with_422() -> None:
    pytest.skip(TODO)


def test_classify_rejects_blank_text_with_422() -> None:
    pytest.skip(TODO)


def test_health_endpoint_ok() -> None:
    pytest.skip(TODO)


def test_classifier_is_not_loaded_per_request() -> None:
    pytest.skip(TODO)
