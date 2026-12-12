"""Test plan: OIDC sign-in and token validation (use `FakeIdp`)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_pkce_challenge_is_s256_of_verifier() -> None:
    pytest.skip(TODO)


def test_authorization_url_has_pkce_and_state() -> None:
    pytest.skip(TODO)


def test_valid_access_token_returns_claims() -> None:
    pytest.skip(TODO)


def test_token_with_foreign_audience_is_rejected() -> None:
    pytest.skip(TODO)


def test_expired_token_is_rejected() -> None:
    pytest.skip(TODO)


def test_wrong_issuer_is_rejected() -> None:
    pytest.skip(TODO)


def test_token_signed_with_other_key_is_rejected() -> None:
    pytest.skip(TODO)


def test_alg_none_token_is_rejected() -> None:
    pytest.skip(TODO)


def test_key_rotation_refreshes_jwks_once() -> None:
    pytest.skip(TODO)


def test_id_token_with_wrong_nonce_is_rejected() -> None:
    pytest.skip(TODO)


def test_id_token_is_not_accepted_as_access_token() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_login_against_keycloak_in_docker() -> None:
    """Authorization code + PKCE against a real Keycloak realm."""
    pytest.skip(TODO)


def test_http_jwks_provider_caches_and_refetches_on_force_refresh() -> None:
    """Drive `HttpJwksProvider` with `httpx2.MockTransport` and a fake clock (no network)."""
    pytest.skip(TODO)


def test_exchange_code_sends_verifier_and_rejects_error_response() -> None:
    """`exchange_code` over `httpx2.MockTransport`: form body has `code_verifier`;
    an `invalid_grant` response raises `TokenRejectedError`."""
    pytest.skip(TODO)
