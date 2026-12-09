"""Test plan: the app with every dependency overridden (no database at all)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_validation_error_uses_the_single_error_format() -> None:
    pytest.skip(TODO)


def test_unexpected_exception_returns_500_without_internals() -> None:
    pytest.skip(TODO)


def test_request_id_is_echoed_and_logged() -> None:
    pytest.skip(TODO)


def test_no_test_touches_the_network() -> None:
    """Prove `--disable-socket` works: opening a TCP socket raises `SocketBlockedError`."""
    pytest.skip(TODO)
