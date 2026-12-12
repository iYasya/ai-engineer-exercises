"""Test plan: HTTP endpoints. Build the app with
`create_app(Settings(_env_file=None), service, metrics)` where `service` uses the fake providers
and records into `metrics`, and call it through `httpx2.ASGITransport`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


async def test_narrate_streams_audio_with_correct_content_type() -> None:
    pytest.skip(TODO)


async def test_narrate_empty_text_is_422() -> None:
    pytest.skip(TODO)


async def test_narrate_is_502_when_every_provider_fails_before_first_byte() -> None:
    pytest.skip(TODO)


async def test_metrics_shows_ttfa_percentiles_and_hit_rate_after_requests() -> None:
    """After 20+ requests `/metrics` shows TTFA p50/p95 and the cache hit rate."""
    pytest.skip(TODO)


async def test_ttfa_is_logged_per_request() -> None:
    pytest.skip(TODO)


def test_provider_is_switched_by_config_only() -> None:
    """`build_provider_chain(Settings(_env_file=None, primary_provider=...), client)` order."""
    pytest.skip(TODO)
