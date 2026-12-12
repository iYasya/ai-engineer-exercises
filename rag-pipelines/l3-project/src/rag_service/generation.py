"""LLM adapter: grounded generation over the retrieved chunks."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Literal

from anthropic import AsyncAnthropic

from rag_service.models import ScoredChunk
from rag_service.protocols import Generation

Effort = Literal["low", "medium", "high", "xhigh", "max"]


class AnthropicGenerator:
    """`Generator` over the Messages API. Real calls are `live` tests only.

    On `claude-opus-5-5` thinking is always on and its tokens count toward `max_tokens`: keep the
    cap generous, steer depth with `output_config={"effort": effort}`, skip `thinking` blocks
    when reading the answer, and never send `temperature`/`top_p`/`top_k` (400 on this model).
    """

    def __init__(
        self,
        client: AsyncAnthropic,
        *,
        model: str,
        max_tokens: int = 16000,
        effort: Effort = "medium",
    ) -> None:
        raise NotImplementedError

    async def generate(self, question: str, context: Sequence[ScoredChunk]) -> Generation:
        """Chunks in `<document id>` tags (see `context.render_documents`), question after
        them. Returns the text and token usage. API errors propagate (the service decides)."""
        raise NotImplementedError


class CitationsApiGenerator:
    """Variant with the Anthropic Citations API: each chunk is a `document` block with
    `"citations": {"enabled": true}`; map the returned citation locations back to chunk ids and
    return the answer with `[chunk_id]` markers plus the quoted passages (extend `Generation`
    or return `Citation.quote`)."""

    def __init__(
        self,
        client: AsyncAnthropic,
        *,
        model: str,
        max_tokens: int = 16000,
        effort: Effort = "medium",
    ) -> None:
        raise NotImplementedError

    async def generate(self, question: str, context: Sequence[ScoredChunk]) -> Generation:
        raise NotImplementedError
