"""Test plan: `AnthropicDraftModel` offline, against a canned HTTP stream (no network).

Build the client as `AsyncAnthropic(api_key="test", http_client=...)` with an `httpx2.AsyncClient`
on an `httpx2.MockTransport` that returns a recorded `text/event-stream` body (`httpx2` is the
SDK's HTTP library; add it to the dev group when you import it).
"""

from __future__ import annotations

import pytest

TODO = "not written yet"


async def test_text_deltas_are_yielded_in_order() -> None:
    pytest.skip(TODO)


async def test_refusal_stop_reason_raises_provider_refusal() -> None:
    """A stream ending with `stop_reason: "refusal"` (after some text) -> `ProviderRefusal`."""
    pytest.skip(TODO)


async def test_api_timeout_raises_provider_timeout() -> None:
    """The transport raises a timeout -> `ProviderTimeout` (set `max_retries=0` on the client)."""
    pytest.skip(TODO)


async def test_request_has_effort_and_no_temperature() -> None:
    """Inspect the captured request body: `output_config.effort`, `max_tokens`, no `temperature`."""
    pytest.skip(TODO)


async def test_aclose_closes_the_http_response() -> None:
    """Stop: after `aclose()` the mocked response stream is closed."""
    pytest.skip(TODO)
