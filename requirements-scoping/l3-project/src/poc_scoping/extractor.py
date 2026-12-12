"""Order extraction from an email: the POC under test."""

from __future__ import annotations

from typing import Literal, Protocol

from anthropic import AsyncAnthropic

from poc_scoping.models import Order

DEFAULT_MODEL = "claude-opus-5-5"


class OrderExtractor(Protocol):
    async def extract(self, email_body: str) -> Order:
        """Return the order found in the email; missing fields stay `None` or empty."""
        ...


class ClaudeOrderExtractor:
    """Extractor backed by the Anthropic API using `client.messages.parse(output_format=Order)`.

    Sends `max_tokens` and `output_config={"effort": effort}`; no `temperature` (rejected on
    Claude Opus 5.5) and no attempt to disable thinking (always on for this model; thinking
    tokens count toward `max_tokens`, so keep it large). Live only: tests use a fake. The
    client is injected so no API key is read at import time.
    """

    def __init__(
        self,
        client: AsyncAnthropic,
        model: str = DEFAULT_MODEL,
        max_tokens: int = 16000,
        effort: Literal["low", "medium", "high", "xhigh", "max"] = "low",
    ) -> None:
        self.client = client
        self.model = model
        self.max_tokens = max_tokens
        self.effort = effort

    async def extract(self, email_body: str) -> Order:
        """Ask the model for an `Order` (`response.parsed_output`). Raises `ValueError` if the
        response does not parse or stops with `refusal` / `max_tokens`."""
        raise NotImplementedError
