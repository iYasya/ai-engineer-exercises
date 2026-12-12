"""Rails: the `Rail` protocol and the Anthropic-backed classifier stub."""

from __future__ import annotations

from typing import Literal, Protocol

import anthropic

from guardrail_layer.models import Direction, RailScore


class Rail(Protocol):
    """A single check. Must be safe to cancel: the middleware cancels slow rails on timeout."""

    name: str
    direction: Direction

    async def score(self, text: str) -> RailScore:
        """Return a risk score for `text`. May raise on classifier failure."""
        ...


class LlmClassifierRail:
    """Rail that asks a Claude model (default `claude-opus-5-5`) to score `text` against a policy.

    Not run in default tests; use `live` tests or inject a fake `Rail` instead.
    """

    def __init__(
        self,
        name: str,
        direction: Direction,
        policy: str,
        client: anthropic.AsyncAnthropic,
        model: str = "claude-opus-5-5",
        max_tokens: int = 16000,
        effort: Literal["low", "medium", "high", "xhigh", "max"] = "low",
    ) -> None:
        self.name = name
        self.direction = direction
        self.policy = policy
        self.client = client
        self.model = model
        self.max_tokens = max_tokens  # thinking counts toward it on Opus 5.5
        self.effort = effort

    async def score(self, text: str) -> RailScore:
        """Ask the model for a structured `RailScore` via `client.messages.parse` with
        `output_format=RailScore`, `max_tokens=self.max_tokens` and
        `output_config={"effort": self.effort}`. No `temperature` and no thinking budget (both 400
        on Opus 5.5); do not force a tool. Check `stop_reason` (`refusal`, `max_tokens`) before
        reading `parsed_output`. Raise on API errors (the middleware applies the fail mode)."""
        raise NotImplementedError
