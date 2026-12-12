"""Real adapters for the `TextModel` and `Reranker` ports. Used only by `live` tests and runs."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Literal

from anthropic import AsyncAnthropic

from retrieval_lab.models import Chunk
from retrieval_lab.ports import TextModel

DEFAULT_MODEL = "claude-opus-5-5"

Effort = Literal["low", "medium", "high", "xhigh", "max"]


class AnthropicTextModel:
    """`TextModel` over the Anthropic Messages API (`client.messages.create`).

    On `claude-opus-5-5` thinking is always on and its tokens count toward `max_tokens`, so keep
    the cap generous and steer depth with `effort` (sent as `output_config={"effort": ...}`).
    Do not send `temperature`/`top_p`/`top_k`: the model rejects them with a 400.
    """

    def __init__(
        self,
        client: AsyncAnthropic,
        *,
        model: str = DEFAULT_MODEL,
        max_tokens: int = 16000,
        effort: Effort = "low",
    ) -> None:
        raise NotImplementedError

    async def complete(self, system: str, user: str) -> str:
        """One `messages.create` call with `system` and one user turn; returns the joined text
        blocks (thinking blocks skipped). API errors propagate (the rewriter decides how to
        degrade); `stop_reason == "max_tokens"` or `"refusal"` raises `RuntimeError`."""
        raise NotImplementedError


class LlmReranker:
    """`Reranker` that asks a `TextModel` to grade each candidate (the live reranker; swap in a
    hosted cross-encoder rerank API if you add its SDK)."""

    def __init__(self, model: TextModel) -> None:
        raise NotImplementedError

    async def rerank(self, query: str, chunks: Sequence[Chunk]) -> list[float]:
        """One score in [0, 1] per chunk, in input order. Unparsable grades count as 0.0."""
        raise NotImplementedError
