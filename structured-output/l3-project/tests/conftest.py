"""Tests never call the model.

`mock_client` is an autospecced `AsyncAnthropic` whose `messages.parse` is an `AsyncMock`:
set its `return_value` (or `side_effect` for a sequence) to a `ParsedMessage`. For the
streaming path, set `messages.stream` yourself, or patch `Extractor` in the API tests.
Alternatively build a real client on `httpx2.MockTransport` to exercise the SDK's parsing:
`AsyncAnthropic(api_key="test", max_retries=0, http_client=httpx2.AsyncClient(transport=...))`.
"""

from __future__ import annotations

from unittest.mock import AsyncMock, MagicMock, create_autospec

import pytest
from anthropic import AsyncAnthropic
from anthropic.resources.messages import AsyncMessages


@pytest.fixture
def mock_client() -> MagicMock:
    """Typed as `MagicMock` so mock attributes type-check; `cast` it to pass into `Extractor`."""
    client: MagicMock = create_autospec(AsyncAnthropic, instance=True)
    client.messages = create_autospec(AsyncMessages, instance=True)
    client.messages.parse = AsyncMock()
    return client
