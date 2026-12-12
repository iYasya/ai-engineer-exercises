"""Token estimates and cost per model alias."""

from __future__ import annotations

from dataclasses import dataclass

from team_gateway.models import ChatCompletionRequest, Usage


@dataclass(frozen=True, slots=True)
class Price:
    input_per_mtok_usd: float
    output_per_mtok_usd: float


def estimate_prompt_tokens(request: ChatCompletionRequest) -> int:
    """Cheap upper-ish estimate of input tokens (e.g. chars/4 plus per-message overhead).

    No tokenizer call: this runs on the hot path before every request.
    """
    raise NotImplementedError


def cost_usd(usage: Usage, price: Price) -> float:
    """Cost of one call. Zero usage costs zero."""
    raise NotImplementedError
