"""Test plan: virtual keys. Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_issued_secret_is_returned_once_and_only_its_hash_is_stored() -> None:
    pytest.skip(TODO)


def test_authenticate_resolves_bearer_secret_to_key() -> None:
    pytest.skip(TODO)


def test_missing_malformed_unknown_and_revoked_keys_all_raise_invalid_key() -> None:
    pytest.skip(TODO)


def test_two_issued_keys_never_share_secret_or_id() -> None:
    pytest.skip(TODO)


def test_provider_keys_never_appear_in_any_response_or_audit_record() -> None:
    pytest.skip(TODO)
