"""Tests never touch the network: build clients on `httpx2.MockTransport`."""

from __future__ import annotations

from collections.abc import Callable

import httpx2
import pytest

Handler = Callable[[httpx2.Request], httpx2.Response]


@pytest.fixture
def mock_client() -> Callable[[Handler], httpx2.AsyncClient]:
    """`mock_client(handler)` returns an AsyncClient whose requests go to `handler`.

    A handler may raise `httpx2.ConnectError` or `httpx2.ReadTimeout` to simulate failures,
    or count calls in a closure to fail the first N attempts.
    """

    def build(handler: Handler) -> httpx2.AsyncClient:
        return httpx2.AsyncClient(transport=httpx2.MockTransport(handler))

    return build
