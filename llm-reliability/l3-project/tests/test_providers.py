"""Test plan: adapters map SDK errors and responses (mock the SDK client)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.parametrize("provider", ["anthropic", "openai"])
@pytest.mark.parametrize("sdk_error", ["rate_limit", "server_error", "timeout", "bad_request"])
def test_sdk_errors_map_to_gateway_errors(provider: str, sdk_error: str) -> None:
    pytest.skip(TODO)


@pytest.mark.parametrize("provider", ["anthropic", "openai"])
def test_response_maps_text_usage_and_request_id(provider: str) -> None:
    pytest.skip(TODO)
