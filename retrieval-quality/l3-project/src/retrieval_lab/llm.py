"""Real adapter for the `TextModel` port (query rewriting). Used only by `live` tests and runs.

The real reranker is the local cross-encoder in `rerank.py`."""

from __future__ import annotations

from typing import Literal

from anthropic import AsyncAnthropic

from retrieval_lab.settings import REWRITE_MODEL

Effort = Literal["low", "medium", "high", "xhigh", "max"]


class AnthropicTextModel:
    """`TextModel` over the Anthropic Messages API (`client.messages.create`).

    The default model is `settings.REWRITE_MODEL` (`claude-haiku-5-5`): rewriting is a bulk role
    (one call per query), so the cheap model is the default; pass `claude-opus-5-5` if quality
    needs it. Both run adaptive thinking by default and its tokens count toward `max_tokens`, so
    keep the cap generous and steer depth with `effort` (sent as `output_config={"effort": ...}`;
    the default `low` suits rewriting). Do not send `temperature`/`top_p`/`top_k`: non-default
    values are rejected with a 400.
    """

    def __init__(
        self,
        client: AsyncAnthropic,
        *,
        model: str = REWRITE_MODEL,
        max_tokens: int = 16000,
        effort: Effort = "low",
    ) -> None:
        raise NotImplementedError

    async def complete(self, system: str, user: str) -> str:
        """One `messages.create` call with `system` and one user turn; returns the joined text
        blocks (thinking blocks skipped). API errors propagate (the rewriter decides how to
        degrade); `stop_reason == "max_tokens"` or `"refusal"` raises `RuntimeError`."""
        raise NotImplementedError
