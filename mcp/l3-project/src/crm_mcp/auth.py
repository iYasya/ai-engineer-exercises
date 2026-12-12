"""OAuth resource-server side: token verification, scope checks and the Protected Resource Metadata.

The authorization server is out of scope: tests mint tokens themselves (see `tests/conftest.py`).
"""

from __future__ import annotations

from mcp.server.auth.provider import AccessToken
from mcp.server.auth.settings import AuthSettings

from crm_mcp.config import Settings


class InsufficientScopeError(Exception):
    """The caller's token lacks a scope the tool needs. Surfaces as an `isError: true` result."""


class JwtTokenVerifier:
    """Implements the SDK's `TokenVerifier` protocol for HS256 JWTs.

    `verify_token` returns an `AccessToken` (with `subject`, `scopes`, `resource`) for a valid
    token and `None` for every invalid one: bad signature, expired, malformed, or an `aud` that
    is not `settings.resource_url` (a token issued for another resource must be rejected here,
    never passed through). It must not raise on bad input and must not log the token.
    """

    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    async def verify_token(self, token: str) -> AccessToken | None:
        raise NotImplementedError


def auth_settings(settings: Settings) -> AuthSettings:
    """`AuthSettings` so the SDK serves `/.well-known/oauth-protected-resource/...` and answers
    401 with a `WWW-Authenticate: Bearer resource_metadata=...` header. Set `required_scopes`,
    `resource_server_url` and decide on `validate_token_resource`."""
    raise NotImplementedError


def require_scope(scope: str) -> AccessToken:
    """Return the current request's access token if it carries `scope`.

    Reads the token from the SDK's request-scoped auth context. Raises `InsufficientScopeError`
    otherwise. Over stdio there is no OAuth: decide (and document) what a missing token means.
    """
    raise NotImplementedError
