"""The real model adapter (the default model is `claude-opus-5-5`)."""

from __future__ import annotations

from graphrag_lab.models import Usage
from graphrag_lab.protocols import T

DEFAULT_MODEL = "claude-opus-5-5"


class AnthropicLLM:
    """`LLM` over the Anthropic Messages API. Only `live` tests may construct and call it.

    On `claude-opus-5-5` thinking is always on and counts toward `max_tokens` (use ~16000 and
    steer depth with `output_config={"effort": ...}`); `temperature`/`top_p`/`top_k` are
    rejected with a 400. Report thinking tokens as part of `Usage.output_tokens`.
    """

    def __init__(self, model: str = DEFAULT_MODEL) -> None:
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
