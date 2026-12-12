"""Rails: the `Rail` protocol and three classifier rails (LLM, OpenAI moderation, Llama Guard)."""

from __future__ import annotations

from typing import Literal, Protocol

import anthropic
import httpx2

from guardrail_layer.models import Direction, RailScore
from guardrail_layer.settings import (
    CLASSIFIER_MAX_TOKENS,
    CLASSIFIER_MODEL,
    LLAMA_GUARD_MODEL,
    MODERATION_MODEL,
    MODERATION_URL,
    OLLAMA_URL,
)


class Rail(Protocol):
    """A single check. Must be safe to cancel: the middleware cancels slow rails on timeout."""

    name: str
    direction: Direction

    async def score(self, text: str) -> RailScore:
        """Return a risk score for `text`. May raise on classifier failure."""
        ...


class LlmClassifierRail:
    """Rail that asks a Claude model to score `text` against a policy. The default is
    `claude-haiku-5-5` (from `settings`): a rail sits on the request path under a 150 ms budget,
    so a small model at `effort: low` with thinking disabled fits where Opus does not.

    Not run in default tests; use `live` tests or inject a fake `Rail` instead.
    """

    def __init__(
        self,
        name: str,
        direction: Direction,
        policy: str,
        client: anthropic.AsyncAnthropic,
        model: str = CLASSIFIER_MODEL,
        max_tokens: int = CLASSIFIER_MAX_TOKENS,
        effort: Literal["low", "medium", "high", "xhigh", "max"] = "low",
    ) -> None:
        self.name = name
        self.direction = direction
        self.policy = policy
        self.client = client
        self.model = model
        self.max_tokens = max_tokens  # thinking is disabled here
        self.effort = effort

    async def score(self, text: str) -> RailScore:
        """Ask the model for a structured `RailScore` via `client.messages.parse` with
        `output_format=RailScore`, `max_tokens=self.max_tokens` and
        `output_config={"effort": self.effort}` and `thinking={"type": "disabled"}` (accepted on
        Haiku 5.5 at effort `high` or below). No `temperature` and no `budget_tokens` (400 on
        Haiku 5.5); do not force a tool. Check `stop_reason` (`refusal`, `max_tokens`) before
        reading `parsed_output`. Raise on API errors (the middleware applies the fail mode)."""
        raise NotImplementedError


class ModerationRail:
    """Rail on OpenAI `omni-moderation-latest` (`POST /v1/moderations`, bearer `OPENAI_API_KEY`).

    The score is the highest category score, `category` is that category's name. Tests feed it
    recorded responses through an `httpx2.MockTransport`; it never calls the network by default.
    """

    def __init__(
        self,
        name: str,
        direction: Direction,
        client: httpx2.AsyncClient,
        api_key: str,
        model: str = MODERATION_MODEL,
        url: str = MODERATION_URL,
    ) -> None:
        self.name = name
        self.direction = direction
        self.client = client
        self.api_key = api_key
        self.model = model
        self.url = url

    async def score(self, text: str) -> RailScore:
        """POST `{"model": ..., "input": text}`; raise on a non-2xx status or a body without
        `results[0].category_scores` (the middleware applies the fail mode)."""
        raise NotImplementedError


class LlamaGuardRail:
    """Rail on Llama Guard 3 served by Ollama (`POST {OLLAMA_URL}/api/chat`, model `llama-guard3`).

    Llama Guard answers `safe` or `unsafe` plus a category code on the next line: the score is
    1.0 for `unsafe` and 0.0 for `safe`, `category` is the code. Anything else raises.
    Tests use recorded responses through an `httpx2.MockTransport`.
    """

    def __init__(
        self,
        name: str,
        direction: Direction,
        client: httpx2.AsyncClient,
        model: str = LLAMA_GUARD_MODEL,
        base_url: str = OLLAMA_URL,
    ) -> None:
        self.name = name
        self.direction = direction
        self.client = client
        self.model = model
        self.base_url = base_url

    async def score(self, text: str) -> RailScore:
        """Send `text` as the user turn (an assistant turn for an OUTPUT rail), parse the verdict
        from `message.content`; raise on a non-2xx status or an unparseable verdict."""
        raise NotImplementedError
