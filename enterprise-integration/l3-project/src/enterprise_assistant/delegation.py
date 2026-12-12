"""Calling downstream APIs on behalf of the user (OBO / RFC 8693), plus a fake downstream."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

import httpx2


class DownstreamForbiddenError(Exception):
    """The downstream API refused the token's identity."""


@dataclass(frozen=True)
class ExchangedToken:
    access_token: str
    audience: str
    expires_in: int


class TokenExchanger(Protocol):
    async def exchange(self, subject_token: str, audience: str) -> ExchangedToken:
        """RFC 8693 token exchange (or Entra OBO) at the IdP's token endpoint."""
        ...


class HttpTokenExchanger:
    """Real `TokenExchanger` for the integration test (Keycloak token exchange or Entra OBO).

    Posts `grant_type=urn:ietf:params:oauth:grant-type:token-exchange`, `subject_token`,
    `subject_token_type=urn:ietf:params:oauth:token-type:access_token` and `audience` to
    `token_endpoint`, authenticated as the confidential backend client. The client secret is
    read from the environment/secret store by the caller, never hard-coded."""

    def __init__(
        self, http: httpx2.AsyncClient, token_endpoint: str, client_id: str, client_secret: str
    ) -> None:
        self.http = http
        self.token_endpoint = token_endpoint
        self.client_id = client_id
        self.client_secret = client_secret

    async def exchange(self, subject_token: str, audience: str) -> ExchangedToken:
        """Return the exchanged token. Raises `DownstreamForbiddenError` when the IdP refuses
        the exchange (e.g. the user may not access `audience`)."""
        raise NotImplementedError


class DownstreamApi(Protocol):
    async def list_documents(self, bearer: str) -> list[str]:
        """Titles visible to the identity inside `bearer`. Raises `DownstreamForbiddenError`."""
        ...


async def call_downstream_as_user(
    exchanger: TokenExchanger, api: DownstreamApi, user_access_token: str, audience: str
) -> list[str]:
    """Exchange the user's token for one aimed at `audience`, then call `api` with it.
    The user's original token is never forwarded, and no shared service-account token is
    ever used. The exchanged token may be cached per (user, audience) until it expires."""
    raise NotImplementedError


class FakeDownstream:
    """Fake downstream API: each user sees only documents granted to them. Working.
    `FakeExchanger` mints `exchanged:<user>` tokens; the API resolves them back to the user."""

    def __init__(self, grants: dict[str, list[str]]) -> None:
        self.grants = grants

    async def list_documents(self, bearer: str) -> list[str]:
        if not bearer.startswith("exchanged:"):
            raise DownstreamForbiddenError("exchanged token required")
        return list(self.grants.get(bearer.removeprefix("exchanged:"), []))


class FakeExchanger:
    """Maps a `user:<id>` access token to `exchanged:<id>`. Working."""

    async def exchange(self, subject_token: str, audience: str) -> ExchangedToken:
        if not subject_token.startswith("user:"):
            raise DownstreamForbiddenError("invalid subject token")
        user = subject_token.removeprefix("user:")
        return ExchangedToken(access_token=f"exchanged:{user}", audience=audience, expires_in=300)
