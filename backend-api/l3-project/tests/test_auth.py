"""Test plan: replace each `pytest.skip` with a real test (use the `client` fixture)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_register_returns_201_without_password_hash() -> None:
    pytest.skip(TODO)


def test_register_duplicate_email_returns_409_error_format() -> None:
    pytest.skip(TODO)


def test_register_invalid_body_returns_422_error_format() -> None:
    pytest.skip(TODO)


def test_login_returns_bearer_token() -> None:
    pytest.skip(TODO)


def test_login_wrong_password_and_unknown_email_look_the_same() -> None:
    pytest.skip(TODO)


def test_expired_or_tampered_token_returns_401() -> None:
    pytest.skip(TODO)
