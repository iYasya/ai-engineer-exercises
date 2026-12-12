"""Integration tests: every tool through a real transport, covering error cases too.
Deselected by default; run with `uv run pytest -m integration`."""

from __future__ import annotations

import pytest

from tests.conftest import TODO

pytestmark = pytest.mark.integration


def test_stdio_subprocess_lists_and_calls_every_tool() -> None:
    """`Client(StdioServerParameters(command="uv", args=["run", "python", "-m", "crm_mcp"]))`."""
    pytest.skip(TODO)


def test_stdio_error_cases_return_is_error() -> None:
    pytest.skip(TODO)


def test_http_server_on_real_port_calls_every_tool_with_bearer_token() -> None:
    """Start uvicorn in a thread on a free port; `Client(streamable_http_client(url,
    http_client=httpx2.AsyncClient(headers={"Authorization": ...})))`."""
    pytest.skip(TODO)


def test_http_without_token_is_unauthorized() -> None:
    pytest.skip(TODO)
