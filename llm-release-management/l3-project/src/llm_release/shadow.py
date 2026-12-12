"""Shadow mode: copy N% of production requests to a candidate; the user never sees the reply."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from datetime import datetime
from typing import Protocol

from llm_release.models import CallRecord, Completion, Frozen, ModelPrice, ReleaseBundle, Request


class ShadowPair(Frozen):
    """Both outputs for offline comparison."""

    request: Request
    primary_bundle_id: str
    candidate_bundle_id: str
    primary_reply: str
    candidate_reply: str | None
    candidate_error: str | None = None


class ShadowClient(Protocol):
    async def complete(self, bundle: ReleaseBundle, request: Request) -> Completion: ...


class ShadowStore(Protocol):
    def save(self, pair: ShadowPair) -> None: ...


class ShadowTraceSink(Protocol):
    """Same shape as `serving.TraceSink`; shadow calls are recorded with `role="shadow"`."""

    def record(self, record: CallRecord) -> None: ...


class ShadowBudget:
    """Separate budget for shadow calls: at most `max_usd` of cost and `max_in_flight` concurrent
    calls. `try_acquire(estimate)` returns False (shadow is skipped, never queued) when
    `spent + reserved + estimate > max_usd` or `max_in_flight` calls are running; otherwise it
    reserves the estimate. `release(estimate, actual)` frees the slot, drops the reservation and
    adds the actual cost (0 for a failed call)."""

    def __init__(self, max_usd: float, max_in_flight: int) -> None:
        raise NotImplementedError

    def try_acquire(self, estimated_cost_usd: float) -> bool:
        raise NotImplementedError

    def release(self, estimated_cost_usd: float, actual_cost_usd: float) -> None:
        raise NotImplementedError


class ShadowRunner:
    """Schedules shadow calls as background tasks.

    `maybe_shadow(request, primary)` returns immediately (no await on the candidate). It is
    sampled deterministically by `sample_percent` with the same hash bucketing as the canary, is
    skipped when the budget is exhausted, and a candidate failure is stored in `candidate_error`
    and never propagates. `drain()` awaits pending tasks (tests, graceful shutdown).

    The budget estimate is the primary's input tokens plus `candidate.params.max_tokens` output at
    `prices[candidate.params.model]`; the actual cost comes from the candidate's usage. Every
    shadow call is also written to `sink` as a `CallRecord` with `role="shadow"`.
    """

    def __init__(
        self,
        candidate: ReleaseBundle,
        sample_percent: float,
        client: ShadowClient,
        store: ShadowStore,
        budget: ShadowBudget,
        sink: ShadowTraceSink,
        prices: Mapping[str, ModelPrice],
        now: Callable[[], datetime],
        monotonic: Callable[[], float],
        salt: str = "shadow",
    ) -> None:
        raise NotImplementedError

    def maybe_shadow(self, request: Request, primary: Completion, primary_bundle_id: str) -> None:
        raise NotImplementedError

    async def drain(self) -> None:
        raise NotImplementedError
