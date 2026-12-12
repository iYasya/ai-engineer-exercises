"""Test plan: providers. Use `httpx2.MockTransport` for the API provider."""

from __future__ import annotations

import pytest

TODO = "not written yet"


async def test_api_provider_streams_chunks_as_they_arrive() -> None:
    pytest.skip(TODO)


async def test_api_provider_maps_5xx_and_timeouts_to_provider_error() -> None:
    pytest.skip(TODO)


def test_build_provider_selects_by_config_and_rejects_unknown_kind() -> None:
    pytest.skip(TODO)


async def test_local_provider_raises_provider_error_when_model_is_missing() -> None:
    pytest.skip(TODO)


@pytest.mark.live
async def test_real_api_provider_returns_audio() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
async def test_local_model_synthesises_on_cpu() -> None:
    pytest.skip(TODO)
