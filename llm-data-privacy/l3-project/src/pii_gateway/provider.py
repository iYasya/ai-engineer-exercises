"""The LLM provider behind a protocol, plus a recording fake."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Protocol

import anthropic

from pii_gateway.config import PROVIDER_EFFORT, PROVIDER_MAX_TOKENS, PROVIDER_MODEL

DEFAULT_MODEL = PROVIDER_MODEL


@dataclass(frozen=True, slots=True)
class ProviderRequest:
    model: str
    system: str
    user_text: str


@dataclass(frozen=True, slots=True)
class ProviderResponse:
    """The answer plus the usage the gateway stores as conversation metadata."""

    text: str
    input_tokens: int
    output_tokens: int


class LlmProvider(Protocol):
    async def complete(self, request: ProviderRequest) -> ProviderResponse:
        """Return the model's text answer and token usage."""
        ...


class AnthropicProvider:
    """Real provider over `AsyncAnthropic.messages.create` (`live` use only, not in tests)."""

    def __init__(
        self,
        client: anthropic.AsyncAnthropic,
        *,
        max_tokens: int = PROVIDER_MAX_TOKENS,
        effort: Literal["low", "medium", "high", "xhigh", "max"] = PROVIDER_EFFORT,
    ) -> None:
        self._client = client
        self._max_tokens = max_tokens  # with Opus 5.5 thinking counts toward it: use ~16000
        self._effort = effort

    async def complete(self, request: ProviderRequest) -> ProviderResponse:
        """One `messages.create` call with `output_config={"effort": ...}` (no `temperature`, no
        `budget_tokens`: both 400 on Haiku 5.5 and Opus 5.5). With the Haiku default also send
        `thinking={"type": "disabled"}`; omit it for Opus 5.5, where it is a 400, and send at
        least 16000 `max_tokens` there (its thinking counts toward the limit).
        Join the `text` blocks; raise on a `refusal` stop reason.
        Usage comes from `response.usage`."""
        raise NotImplementedError


class RecordingProvider:
    """Test infrastructure (already working): records requests, answers with `reply(request)`.

    `bodies` holds the exact text that would leave the process (`system` + `user_text`), so a
    test can assert that no original PII value is in it.
    """

    def __init__(self, reply: str | None = None) -> None:
        self.requests: list[ProviderRequest] = []
        self._reply = reply

    @property
    def bodies(self) -> list[str]:
        return [f"{r.system}\n{r.user_text}" for r in self.requests]

    async def complete(self, request: ProviderRequest) -> ProviderResponse:
        self.requests.append(request)
        text = self._reply if self._reply is not None else f"Summary: {request.user_text}"
        return ProviderResponse(
            text=text, input_tokens=len(self.bodies[-1]), output_tokens=len(text)
        )
