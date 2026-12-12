"""Test infrastructure that works: a scripted LLM client, a manual clock, an in-memory trace sink
and shadow store, and builders for bundles and call records. No network, no sleeping."""

from __future__ import annotations

from collections.abc import Callable
from datetime import UTC, datetime, timedelta

import pytest

from llm_release.models import (
    CallRecord,
    Completion,
    ModelParams,
    PromptVersion,
    ReleaseBundle,
    Request,
)
from llm_release.shadow import ShadowPair

T0 = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


def make_bundle(
    text: str = "Draft a reply.", version: int = 1, bundle_id: str = "b_a"
) -> ReleaseBundle:
    """A bundle with a hand-set id, so tests of other modules do not depend on hashing."""
    return ReleaseBundle(
        bundle_id=bundle_id,
        prompt=PromptVersion(name="ticket-reply", version=version, text=text),
        params=ModelParams(),
        tool_schema_version="1",
    )


def make_record(
    bundle_id: str,
    *,
    at: datetime = T0,
    latency_ms: float = 800.0,
    cost_usd: float = 0.002,
    error: str | None = None,
    judge_pass: bool | None = True,
    role: str = "primary",
    user_id: str = "u1",
) -> CallRecord:
    return CallRecord.model_validate(
        {
            "trace_id": f"t-{bundle_id}-{at.timestamp()}-{user_id}",
            "user_id": user_id,
            "bundle_id": bundle_id,
            "role": role,
            "started_at": at,
            "latency_ms": latency_ms,
            "cost_usd": cost_usd,
            "error": error,
            "judge_pass": judge_pass,
        }
    )


class ManualClock:
    """Callable returning seconds; `advance` moves it. Also gives datetimes."""

    def __init__(self) -> None:
        self.seconds = 0.0

    def __call__(self) -> float:
        return self.seconds

    def advance(self, seconds: float) -> None:
        self.seconds += seconds

    def now(self) -> datetime:
        return T0 + timedelta(seconds=self.seconds)


class ScriptedLLM:
    """An `LLMClient`/`ShadowClient` whose replies depend on the bundle id.

    `replies[bundle_id]` is a text, or an Exception instance to raise. Counts calls per bundle.
    """

    def __init__(self, replies: dict[str, str | Exception]) -> None:
        self.replies = replies
        self.calls: list[tuple[str, str]] = []

    async def complete(self, bundle: ReleaseBundle, request: Request) -> Completion:
        self.calls.append((bundle.bundle_id, request.user_id))
        reply = self.replies[bundle.bundle_id]
        if isinstance(reply, Exception):
            raise reply
        return Completion(text=reply, input_tokens=100, output_tokens=40)


class ListSink:
    """Implements `TraceSink` by appending."""

    def __init__(self) -> None:
        self.records: list[CallRecord] = []

    def record(self, record: CallRecord) -> None:
        self.records.append(record)


class ListShadowStore:
    def __init__(self) -> None:
        self.pairs: list[ShadowPair] = []

    def save(self, pair: ShadowPair) -> None:
        self.pairs.append(pair)


def seeded_window(
    baseline_id: str,
    canary_id: str,
    *,
    n: int = 200,
    canary_error_rate: float = 0.0,
    canary_judge_pass_rate: float = 0.9,
    canary_latency_ms: float = 800.0,
    canary_cost_usd: float = 0.002,
) -> list[CallRecord]:
    """Deterministic records for both bundles inside one window starting at `T0`. The first
    `canary_error_rate * n` canary calls fail, the first `canary_judge_pass_rate * n` pass.
    Baseline: 800 ms, 0.002 USD, 90% judge pass."""
    records: list[CallRecord] = []
    for i in range(n):
        at = T0 + timedelta(seconds=i)
        records.append(make_record(baseline_id, at=at, user_id=f"b{i}", judge_pass=i < 0.9 * n))
        records.append(
            make_record(
                canary_id,
                at=at,
                user_id=f"c{i}",
                latency_ms=canary_latency_ms,
                cost_usd=canary_cost_usd,
                error="boom" if i < canary_error_rate * n else None,
                judge_pass=i < canary_judge_pass_rate * n,
            )
        )
    return records


@pytest.fixture
def clock() -> ManualClock:
    return ManualClock()


@pytest.fixture
def sink() -> ListSink:
    return ListSink()


@pytest.fixture
def baseline() -> ReleaseBundle:
    return make_bundle("Draft a polite reply.", 1, "b_base")


@pytest.fixture
def candidate() -> ReleaseBundle:
    return make_bundle("Draft a short polite reply.", 2, "b_cand")


@pytest.fixture
def user_ids() -> Callable[[int], list[str]]:
    return lambda n: [f"user-{i}" for i in range(n)]
