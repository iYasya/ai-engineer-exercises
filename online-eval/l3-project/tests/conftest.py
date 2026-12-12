"""Test infrastructure: a trace factory, a seeded in-memory store, a scripted `FakeJudge`.
Nothing here touches the network, a database or a real model."""

from __future__ import annotations

import itertools
from collections.abc import Callable
from datetime import UTC, date, datetime

import pytest

from online_eval.models import JudgeVerdict, TraceRecord, Variant
from online_eval.store import InMemoryTraceStore

DAY = date(2026, 3, 10)

TraceFactory = Callable[..., TraceRecord]


@pytest.fixture
def make_trace() -> TraceFactory:
    counter = itertools.count(1)

    def factory(**overrides: object) -> TraceRecord:
        n = next(counter)
        fields: dict[str, object] = {
            "trace_id": f"t{n:03d}",
            "user_id": f"u{n:03d}",
            "created_at": datetime(2026, 3, 10, 12, 0, tzinfo=UTC),
            "input_text": "I was charged twice for my last order",
            "output_text": "PAYMENT / payment_issue",
            "prompt_version": "p1",
            "model_version": "claude-haiku-5-5",
            "variant": Variant.CONTROL,
        }
        fields.update(overrides)
        return TraceRecord.model_validate(fields)

    return factory


@pytest.fixture
def store() -> InMemoryTraceStore:
    return InMemoryTraceStore()


@pytest.fixture
def seeded_store(store: InMemoryTraceStore, make_trace: TraceFactory) -> InMemoryTraceStore:
    """20 traces on `DAY`: 10 on prompt p1, 10 on p2; s00 and s01 have a guardrail hit."""
    for i in range(20):
        store.add_trace(
            make_trace(
                trace_id=f"s{i:02d}",
                prompt_version="p1" if i < 10 else "p2",
                guardrail_fired=i < 2,
            )
        )
    return store


class FakeJudge:
    """Passes every trace except the ids in `failing`; raises for the ids in `broken`."""

    def __init__(
        self,
        failing: set[str] | None = None,
        broken: set[str] | None = None,
        version: str = "judge-v1",
    ) -> None:
        self.version = version
        self.failing = failing or set()
        self.broken = broken or set()
        self.seen: list[str] = []

    async def judge(self, trace: TraceRecord) -> JudgeVerdict:
        self.seen.append(trace.trace_id)
        if trace.trace_id in self.broken:
            raise RuntimeError("judge call failed")
        return JudgeVerdict(
            trace_id=trace.trace_id,
            judge_version=self.version,
            passed=trace.trace_id not in self.failing,
            reasoning="scripted",
        )
