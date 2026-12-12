"""Limits enforced in code: steps, tokens, cost and delegation depth."""

from __future__ import annotations

from dataclasses import dataclass

from research_system.models import RunState, StopReason, Usage


@dataclass(frozen=True, slots=True)
class Budget:
    max_steps: int = 20
    max_tokens: int = 60_000
    max_cost_usd: float = 1.0
    max_depth: int = 2  # supervisor is depth 0; a delegate of a delegate is depth 2


@dataclass(frozen=True, slots=True)
class Pricing:
    """USD per million tokens, plus the web search price. Fill the token prices from the current
    price list; web search is $10 per 1,000 searches on the Claude API (failed searches are not
    billed), so `web_search_per_1000` defaults to 10.0."""

    input_per_mtok: float
    output_per_mtok: float
    web_search_per_1000: float = 10.0


def cost_usd(usage: Usage, pricing: Pricing) -> float:
    """Cost of one call: tokens at the per-million prices plus `usage.web_searches` at
    `web_search_per_1000` / 1000. Zero usage costs zero."""
    raise NotImplementedError


def check_budget(state: RunState, budget: Budget, next_depth: int) -> StopReason | None:
    """Called before every agent invocation. Returns why the run must stop, or None.
    Executed steps reaching `max_steps` -> STEP_LIMIT; summed tokens reaching `max_tokens` ->
    TOKEN_LIMIT; summed cost (web searches included) reaching `max_cost_usd` -> COST_LIMIT;
    `next_depth > max_depth` -> DEPTH_LIMIT. Document the check order here; it must be
    deterministic. Tokens and cost are summed over `StepRecord.usage` / `StepRecord.cost_usd` of
    every step, which include retried attempts and degraded steps (see
    `resilience.Invocation.usage`)."""
    raise NotImplementedError
