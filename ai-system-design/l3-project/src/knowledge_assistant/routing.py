"""Routing policy: which model first, which models as fallback, per tenant and per request."""

from __future__ import annotations

from dataclasses import dataclass

from knowledge_assistant.tenancy import TenantContext


@dataclass(frozen=True, slots=True)
class Route:
    model: str
    fallbacks: tuple[str, ...] = ()
    reason: str = ""  # recorded on the trace so a routing decision can be audited


@dataclass(frozen=True, slots=True)
class RoutingConfig:
    small_model: str
    large_model: str
    fallback_models: tuple[str, ...]
    long_prompt_chars: int = 4000  # prompts above this count as "hard"


def choose_route(ctx: TenantContext, prompt: str, config: RoutingConfig) -> Route:
    """Pick the primary model and fallbacks for one request.

    Policy: small model by default, large model for hard requests (long prompt, or a tenant
    plan that asks for it). Every model in the result must be in `ctx.plan.allowed_models`;
    disallowed fallbacks are dropped. Raises `ModelNotAllowed` if nothing usable remains.
    """
    raise NotImplementedError


class ModelNotAllowed(Exception):
    """The tenant's plan allows none of the models the policy selected."""
