"""OIDC: PKCE, ID/access token validation, plus `FakeIdp` (working test infrastructure)."""

from __future__ import annotations

import time
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Protocol

import httpx2
import jwt
from cryptography.hazmat.primitives.asymmetric import rsa


class TokenRejectedError(Exception):
    """A token failed validation (bad signature, `iss`, `aud`, `exp`, or missing claim)."""


@dataclass(frozen=True)
class PkcePair:
    verifier: str
    challenge: str  # S256


def make_pkce_pair() -> PkcePair:
    """Random `code_verifier` (43-128 chars, unreserved chars) and its S256 `code_challenge`
    (base64url without padding of SHA-256(verifier))."""
    raise NotImplementedError


def build_authorization_url(
    authorize_endpoint: str, client_id: str, redirect_uri: str, state: str, pkce: PkcePair
) -> str:
    """Authorization-code request URL: scope `openid`, `code_challenge_method=S256`, `state`."""
    raise NotImplementedError


class JwksProvider(Protocol):
    """Source of the IdP's public keys. Real impl fetches and caches the JWKS over HTTP."""

    async def get_signing_key(self, kid: str, *, force_refresh: bool = False) -> Any:
        """Public key for `kid`. `force_refresh` bypasses the cache (key rotation).
        Raises `KeyError` when `kid` is not in the (possibly cached) key set."""
        ...


class HttpJwksProvider:
    """Real `JwksProvider`: fetches `jwks_uri` with `http` and caches the keys for `ttl_s`
    seconds (measured by `clock`). Used by the Keycloak integration test."""

    def __init__(
        self,
        jwks_uri: str,
        http: httpx2.AsyncClient,
        *,
        ttl_s: float = 3600.0,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self.jwks_uri = jwks_uri
        self.http = http
        self.ttl_s = ttl_s
        self.clock = clock

    async def get_signing_key(self, kid: str, *, force_refresh: bool = False) -> Any:
        """Return the key for `kid` from the cached JWKS (`jwt.PyJWK(...).key`). Fetch when the
        cache is empty, older than `ttl_s` or `force_refresh` is set. Raises `KeyError` for an
        unknown `kid` and `httpx2.HTTPError` when the fetch fails."""
        raise NotImplementedError


@dataclass(frozen=True)
class TokenSet:
    """Token endpoint response of the authorization-code grant."""

    access_token: str
    id_token: str
    expires_in: int
    refresh_token: str | None = None


async def exchange_code(
    http: httpx2.AsyncClient,
    token_endpoint: str,
    *,
    client_id: str,
    code: str,
    redirect_uri: str,
    pkce: PkcePair,
) -> TokenSet:
    """Redeem an authorization code at the token endpoint (`grant_type=authorization_code`,
    `code_verifier=pkce.verifier`; public client, no secret). Raises `TokenRejectedError` on an
    error response (e.g. `invalid_grant` for a reused code or a wrong verifier). Validate the
    returned ID token with `TokenValidator.validate_id_token` before trusting it."""
    raise NotImplementedError


class TokenValidator:
    def __init__(self, issuer: str, audience: str, jwks: JwksProvider, leeway_s: int = 0) -> None:
        self.issuer = issuer
        self.audience = audience
        self.jwks = jwks
        self.leeway_s = leeway_s

    async def validate_access_token(self, token: str) -> dict[str, Any]:
        """Verify signature (via JWKS, algorithm allow-list, never `none`), `iss`, `aud`,
        `exp`. Return the claims. Raise `TokenRejectedError` for any failure, including a
        token whose `aud` is another application and an expired token. An unknown `kid`
        triggers exactly one forced JWKS refresh before rejecting."""
        raise NotImplementedError

    async def validate_id_token(self, token: str, *, nonce: str, client_id: str) -> dict[str, Any]:
        """Like access-token validation, but `aud` must be `client_id` and `nonce` must match.
        An ID token is for the client; it must never be accepted as an API access token."""
        raise NotImplementedError


class FakeIdp:
    """In-memory IdP and JwksProvider with a cached key set. Already working.

    `issue` signs with the current key. `rotate_key` makes a new current key, but the JWKS the
    provider serves stays stale (old keys only) until a call with `force_refresh=True`, like a
    real cached JWKS. Every `get_signing_key` call is recorded in `jwks_calls` as
    `(kid, force_refresh)`, so tests can assert "exactly one forced refresh"."""

    def __init__(self, issuer: str = "https://idp.test", kid: str = "k1") -> None:
        self.issuer = issuer
        self.kid = kid
        self._key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        self._keys: dict[str, rsa.RSAPrivateKey] = {kid: self._key}
        self._served: dict[str, rsa.RSAPublicKey] = {kid: self._key.public_key()}
        self.jwks_calls: list[tuple[str, bool]] = []

    def issue(
        self,
        sub: str,
        audience: str,
        *,
        expires_in: int = 300,
        extra: dict[str, Any] | None = None,
        signing_key: rsa.RSAPrivateKey | None = None,
    ) -> str:
        now = int(time.time())
        claims: dict[str, Any] = {
            "iss": self.issuer,
            "sub": sub,
            "aud": audience,
            "iat": now,
            "exp": now + expires_in,
            **(extra or {}),
        }
        return jwt.encode(
            claims, signing_key or self._key, algorithm="RS256", headers={"kid": self.kid}
        )

    def rotate_key(self, new_kid: str) -> None:
        """New signing key under `new_kid`; old keys stay published (overlap window)."""
        self.kid = new_kid
        self._key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        self._keys[new_kid] = self._key

    async def get_signing_key(self, kid: str, *, force_refresh: bool = False) -> Any:
        self.jwks_calls.append((kid, force_refresh))
        if force_refresh:
            self._served = {k: v.public_key() for k, v in self._keys.items()}
        if kid not in self._served:
            raise KeyError(kid)
        return self._served[kid]
