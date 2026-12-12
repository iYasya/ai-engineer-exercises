"""The LLM gateway: tenant quota -> route -> call with fallback -> settle usage -> trace."""

from __future__ import annotations

from dataclasses import dataclass

from knowledge_assistant.llm import LlmClient
from knowledge_assistant.quotas import QuotaEnforcer
from knowledge_assistant.routing import RoutingConfig
from knowledge_assistant.tenancy import TenantContext
from knowledge_assistant.tracing import Tracer


@dataclass(frozen=True, slots=True)
class GatewayResult:
    text: str
    model: str  # the model that actually answered
    fallback_used: bool
    input_tokens: int
    output_tokens: int


class AllModelsFailed(Exception):
    """Primary and every fallback failed with retryable errors (HTTP 502/503)."""


class Gateway:
    def __init__(
        self,
        llm: LlmClient,
        quotas: QuotaEnforcer,
        routing: RoutingConfig,
        tracer: Tracer,
    ) -> None:
        self._llm = llm
        self._quotas = quotas
        self._routing = routing
        self._tracer = tracer

    async def complete(self, ctx: TenantContext, prompt: str) -> GatewayResult:
        """Run one tenant's prompt through quota, routing and fallback.

        Order: estimate tokens -> `QuotaEnforcer.reserve` (QuotaExceeded propagates, no LLM call)
        -> `choose_route` -> try the primary, move to the next model only on a retryable
        `LlmError` (a non-retryable one is raised at once) -> `settle` with real usage, or with 0
        on failure -> raise `AllModelsFailed` if every model failed. `max_tokens` is capped
        by `ctx.plan.max_output_tokens`; `effort` comes from `llm.EFFORT_BY_MODEL` (default
        "medium"). Spans: `gateway.complete` with a child `llm.call` per attempt,
        carrying the route reason, model and token counts.
        """
        raise NotImplementedError
