"""Working test infrastructure: deterministic clock, scripted upstream, in-memory stores."""

from __future__ import annotations

import itertools
from collections.abc import AsyncIterator

from team_gateway.audit import AuditRecord
from team_gateway.keys import VirtualKey
from team_gateway.models import (
    ChatCompletionChunk,
    ChatCompletionRequest,
    ChatCompletionResponse,
    Choice,
    Message,
    Usage,
)
from team_gateway.routing import Deployment
from team_gateway.upstream import UpstreamError


class FakeClock:
    def __init__(self, start: float = 1_000_000.0) -> None:
        self.t = start

    def now(self) -> float:
        return self.t

    def advance(self, seconds: float) -> None:
        self.t += seconds


class FixedRandom:
    """`Random` returning a scripted cycle of values in [0, 1)."""

    def __init__(self, *values: float) -> None:
        self._values = itertools.cycle(values or (0.0,))

    def random(self) -> float:
        return next(self._values)


class DictKeyStore:
    def __init__(self) -> None:
        self.by_hash: dict[str, VirtualKey] = {}

    async def put(self, key: VirtualKey) -> None:
        self.by_hash[key.secret_hash] = key

    async def get_by_hash(self, secret_hash: str) -> VirtualKey | None:
        return self.by_hash.get(secret_hash)

    async def revoke(self, key_id: str) -> None:
        for h, k in list(self.by_hash.items()):
            if k.key_id == key_id:
                self.by_hash[h] = VirtualKey(
                    key_id=k.key_id,
                    team=k.team,
                    secret_hash=k.secret_hash,
                    limits=k.limits,
                    allowed_models=k.allowed_models,
                    revoked=True,
                )


class ListAuditSink:
    def __init__(self) -> None:
        self.records: list[AuditRecord] = []

    async def write(self, record: AuditRecord) -> None:
        self.records.append(record)

    async def read(
        self, since: float, until: float, key_id: str | None = None
    ) -> list[AuditRecord]:
        return [
            r
            for r in self.records
            if since <= r.ts < until and (key_id is None or r.key_id == key_id)
        ]


def ok_response(model: str, prompt: int = 10, completion: int = 5) -> ChatCompletionResponse:
    return ChatCompletionResponse(
        id="cmpl-fake",
        model=model,
        choices=[Choice(message=Message(role="assistant", content="hi"))],
        usage=Usage(prompt_tokens=prompt, completion_tokens=completion),
    )


class FaultyUpstream:
    """Per-deployment fault injection. `down` deployments raise a retryable 503; `fail_with` maps a
    deployment id to a specific `UpstreamError` (e.g. a non-retryable 400); `calls` records every
    attempt as `(deployment_id, provider_model)`; `latency` is charged to the fake clock (also on
    the first chunk of a stream)."""

    def __init__(self, clock: FakeClock) -> None:
        self._clock = clock
        self.down: set[str] = set()
        self.fail_with: dict[str, UpstreamError] = {}
        self.latency: dict[str, float] = {}
        self.calls: list[tuple[str, str]] = []
        self.break_stream_after: int | None = None

    async def complete(
        self, deployment: Deployment, request: ChatCompletionRequest
    ) -> ChatCompletionResponse:
        self.calls.append((deployment.deployment_id, deployment.provider_model))
        self._clock.advance(self.latency.get(deployment.deployment_id, 0.0))
        self._raise_if_faulty(deployment)
        return ok_response(request.model)

    def _raise_if_faulty(self, deployment: Deployment) -> None:
        if deployment.deployment_id in self.fail_with:
            raise self.fail_with[deployment.deployment_id]
        if deployment.deployment_id in self.down:
            raise UpstreamError("503 from fake", status=503, retryable=True)

    def stream(
        self, deployment: Deployment, request: ChatCompletionRequest
    ) -> AsyncIterator[ChatCompletionChunk]:
        return self._stream(deployment, request)

    async def _stream(
        self, deployment: Deployment, request: ChatCompletionRequest
    ) -> AsyncIterator[ChatCompletionChunk]:
        self.calls.append((deployment.deployment_id, deployment.provider_model))
        self._clock.advance(self.latency.get(deployment.deployment_id, 0.0))
        self._raise_if_faulty(deployment)
        for i in range(3):
            if self.break_stream_after == i:
                raise UpstreamError("stream broke", status=None, retryable=True)
            yield ChatCompletionChunk(id="cmpl-fake", model=request.model, delta=f"t{i}")
        yield ChatCompletionChunk(
            id="cmpl-fake",
            model=request.model,
            finish_reason="stop",
            usage=Usage(prompt_tokens=10, completion_tokens=3),
        )
