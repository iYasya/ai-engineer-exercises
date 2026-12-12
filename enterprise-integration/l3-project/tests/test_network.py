"""Test plan: private connectivity and keyless auth (no network by default)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_public_address_is_not_private() -> None:
    pytest.skip(TODO)


def test_mixed_public_and_private_resolution_fails() -> None:
    pytest.skip(TODO)


def test_unresolvable_host_is_not_private() -> None:
    pytest.skip(TODO)


def test_static_keys_in_env_are_rejected() -> None:
    pytest.skip(TODO)


def test_client_built_without_explicit_key() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_endpoint_unreachable_from_outside_the_network() -> None:
    """Run from a machine outside the VPC/VNet; needs a real deployment."""
    pytest.skip(TODO)
