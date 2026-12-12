"""Test plan: OAuth on the HTTP app. Use `httpx2.AsyncClient(transport=httpx2.ASGITransport(app))`
against `create_http_app(...)`: it runs in-process, so these are not integration tests.

`ASGITransport` does not run the app's lifespan, and the Streamable HTTP session manager needs it
("Task group is not initialized"), so wrap authenticated calls in
`async with app.router.lifespan_context(app):`. For calls through the MCP client pass the same
`httpx2` client: `Client(streamable_http_client(url, http_client=client_with_auth_header))`."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_protected_resource_metadata_is_published() -> None:
    """GET `/.well-known/oauth-protected-resource/mcp`: `resource` and `authorization_servers`."""
    pytest.skip(TODO)


def test_no_token_gets_401_with_www_authenticate_pointing_to_metadata() -> None:
    pytest.skip(TODO)


def test_token_for_another_audience_is_rejected() -> None:
    pytest.skip(TODO)


def test_expired_token_is_rejected() -> None:
    pytest.skip(TODO)


def test_token_with_bad_signature_is_rejected() -> None:
    pytest.skip(TODO)


def test_read_scope_token_can_call_read_tools() -> None:
    pytest.skip(TODO)


def test_read_scope_token_cannot_call_write_tools() -> None:
    """Expect an `isError` result (or 403 `insufficient_scope`): decide, document and assert."""
    pytest.skip(TODO)


def test_write_scope_token_can_call_write_tools() -> None:
    pytest.skip(TODO)


def test_verifier_returns_none_for_garbage_and_never_raises() -> None:
    pytest.skip(TODO)


def test_foreign_origin_header_gets_403() -> None:
    pytest.skip(TODO)


def test_request_without_origin_header_is_allowed() -> None:
    pytest.skip(TODO)


def test_http_app_is_stateless_second_instance_accepts_same_token() -> None:
    """Two apps from `create_http_app`; a call that hit one works against the other."""
    pytest.skip(TODO)
