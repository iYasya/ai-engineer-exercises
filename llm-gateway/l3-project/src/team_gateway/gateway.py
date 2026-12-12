"""The request pipeline: auth, access, limits, budget, route, upstream, settle, audit."""

from __future__ import annotations

from collections.abc import AsyncIterator
from dataclasses import dataclass

from team_gateway.audit import AuditSink
from team_gateway.clock import Clock
from team_gateway.keys import KeyService
from team_gateway.limits import BudgetLedger, RateLimiter
from team_gateway.models import ChatCompletionChunk, ChatCompletionRequest, ChatCompletionResponse
from team_gateway.pricing import Price
from team_gateway.routing import Router
from team_gateway.upstream import Upstream


@dataclass(frozen=True, slots=True)
class GatewayDeps:
    keys: KeyService
    limiter: RateLimiter
    ledger: BudgetLedger
    router: Router
    upstream: Upstream
    audit: AuditSink
    clock: Clock
    prices: dict[str, Price]  # by public alias
    default_max_tokens: int = 1024
    max_attempts: int = 2  # distinct deployments tried per request


class Gateway:
    """One replica. Replicas share every store; a `Gateway` holds no limit state itself."""

    def __init__(self, deps: GatewayDeps) -> None:
        self.deps = deps

    async def complete(
        self, authorization: str | None, request: ChatCompletionRequest
    ) -> ChatCompletionResponse:
        """Run the full pipeline for a non-streaming call.

        Order matters: authenticate (401), model access (403), rate limit reserve (429), budget
        check (429), then up to `deps.max_attempts` attempts over distinct deployments of the
        alias: retryable `UpstreamError` -> `report_failure` and try another; a non-retryable one
        is raised at once; success -> `report_success`. When
        no deployment is left raise `NoHealthyDeployment`. Always settle the reservation (with 0
        on failure) and, on success, `ledger.record` the cost from `deps.prices[request.model]`.

        Audit: once the key is authenticated, write exactly one audit record whatever the outcome
        (`forbidden`, `rate_limited`, `budget_exceeded`, `upstream_error` also for
        `NoHealthyDeployment`, `ok`). A 401 has no key to attribute it to and is not audited.
        """
        raise NotImplementedError

    def stream(
        self, authorization: str | None, request: ChatCompletionRequest
    ) -> AsyncIterator[ChatCompletionChunk]:
        """Same pipeline for streaming; failover is only possible before the first chunk.

        A stream broken mid-way is settled with the tokens actually delivered and audited as
        `upstream_error`; it is never silently restarted on another deployment.
        """
        raise NotImplementedError
