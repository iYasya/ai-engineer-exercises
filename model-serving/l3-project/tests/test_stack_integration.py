"""Test plan: replace each `pytest.skip` with a real test.

Needs the running stack; deselected by default (`pytest -m integration`).
"""

from __future__ import annotations

import pytest

TODO = "not written yet"

pytestmark = pytest.mark.integration


def test_compose_up_becomes_healthy_and_serves_chat_completion() -> None:
    """Needs Docker and a GPU."""
    pytest.skip(TODO)


def test_request_without_key_gets_401_and_with_key_succeeds() -> None:
    pytest.skip(TODO)


def test_metrics_expose_required_series_under_load() -> None:
    pytest.skip(TODO)


def test_streaming_request_through_proxy_is_not_buffered() -> None:
    pytest.skip(TODO)
