"""Test plan: downstream calls with the user's delegated identity."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_exchanged_token_is_used_not_the_user_token() -> None:
    pytest.skip(TODO)


def test_user_sees_only_own_documents_downstream() -> None:
    pytest.skip(TODO)


def test_two_users_get_different_results_from_same_backend() -> None:
    pytest.skip(TODO)


def test_no_shared_service_account_token_is_ever_sent() -> None:
    pytest.skip(TODO)


def test_failed_exchange_surfaces_as_error() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_token_exchange_against_keycloak() -> None:
    """`HttpTokenExchanger` against a Keycloak realm with token exchange enabled."""
    pytest.skip(TODO)
