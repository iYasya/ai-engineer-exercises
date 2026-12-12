"""The real model adapter. Model ids come from `config.ModelSettings`, one per role."""

from __future__ import annotations

from typing import Literal

from graphrag_lab.config import LLMRole, ModelSettings
from graphrag_lab.models import Usage
from graphrag_lab.protocols import T

Effort = Literal["low", "medium", "high", "xhigh", "max"]


class AnthropicLLM:
    """`LLM` over the Anthropic Messages API. Only `live` tests may construct and call it.

    One instance per role: extraction, summary and answer use `claude-haiku-5-5` (bulk roles), the
    judge uses `claude-opus-5-5` (see `ModelSettings`). Both models think adaptively by default
    and thinking counts toward `max_tokens` (use ~16000 and steer depth with
    `output_config={"effort": ...}`); non-default `temperature`/`top_p`/`top_k` are rejected with
    a 400. Report thinking tokens as part of `Usage.output_tokens`.
    """

    def __init__(self, model: str, *, max_tokens: int = 16000, effort: Effort = "medium") -> None:
        """`max_tokens` and `effort` go into every request (`effort` as
        `output_config={"effort": effort}`); thinking is never configured explicitly."""
        raise NotImplementedError

    @classmethod
    def for_role(
        cls,
        role: LLMRole,
        settings: ModelSettings | None = None,
        *,
        max_tokens: int = 16000,
        effort: Effort = "medium",
    ) -> AnthropicLLM:
        """Build the adapter for `role` from `settings` (default `ModelSettings.from_env()`),
        passing `max_tokens` and `effort` through (e.g. `low` for bulk extraction)."""
        raise NotImplementedError

    def complete(self, system: str, prompt: str) -> tuple[str, Usage]:
        """Plain text reply plus token usage from the response."""
        raise NotImplementedError

    def extract(self, system: str, prompt: str, model: type[T]) -> tuple[T, Usage]:
        """Structured output validated against `model`: use `client.messages.parse(...,
        output_format=model)` and read `parsed_output`. Do not force a tool (`tool_choice` of type
        `tool`/`any`): current Claude models reject it together with extended/adaptive thinking.

        Raises: `ValueError` when the reply does not validate.
        """
        raise NotImplementedError
