"""Model access. The pipeline depends on the `LLMClient` protocol only."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Protocol

Effort = Literal["low", "medium", "high", "xhigh", "max"]


@dataclass(frozen=True, slots=True)
class Completion:
    text: str
    model: str  # the exact model id the provider reports; goes into provenance
    input_tokens: int
    output_tokens: int


class LLMClient(Protocol):
    def complete(self, *, system: str, user: str, model: str) -> Completion:
        """One call. Raises on transport errors; never returns partial text.

        No `temperature`: `claude-opus-5-5` rejects sampling parameters with a 400, so diversity
        comes from the grid, personas, seeds and prompt variation, not from sampling.
        """
        ...


class AnthropicClient:
    """Real client over `anthropic.Anthropic().messages.create`. Used only by `live` tests and the
    CLI; construct the SDK lazily so importing the package needs no API key.

    Opus 5.5 always thinks (adaptive) and thinking counts toward `max_tokens`, so keep it large
    and control depth with `output_config={"effort": ...}` (its default is `medium`). Check
    `stop_reason` (`max_tokens`, `refusal`) and raise instead of returning partial text.
    """

    def __init__(self, max_tokens: int = 16000, effort: Effort = "medium") -> None:
        self.max_tokens = max_tokens
        self.effort = effort

    def complete(self, *, system: str, user: str, model: str) -> Completion:
        raise NotImplementedError
