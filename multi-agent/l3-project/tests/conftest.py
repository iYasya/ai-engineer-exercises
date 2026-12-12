"""Tests never touch the network or a real model. `ScriptedRunner` replays agent outcomes,
`ScriptedApproval` replays human decisions, `InMemoryRunStore` can simulate a crash, and `deps`
builds `SupervisorDeps` around them with a recording `sleep` so retries never wait. `result`
builds an `AgentResult`; `question_set` gives 15 questions for the evaluation tests."""

from __future__ import annotations

import json
from collections.abc import Callable, Mapping
from pathlib import Path

import pytest

from research_system.agents import ScriptedRunner
from research_system.approval import Decision, RecordingSender, ScriptedApproval
from research_system.budget import Budget, Pricing
from research_system.evaluation import Question, load_questions
from research_system.models import AgentName, AgentResult, Source, Usage
from research_system.resilience import RetryPolicy
from research_system.store import InMemoryRunStore
from research_system.supervisor import SupervisorDeps
from research_system.tools import FakeDocumentSearch

PRICING = Pricing(input_per_mtok=5.0, output_per_mtok=25.0)


def result(
    text: str = "ok", *, tokens: int = 100, sources: list[Source] | None = None
) -> AgentResult:
    """An agent result; `tokens` is the total, split 80/20 between input and output."""
    return AgentResult(
        text=text,
        usage=Usage(input_tokens=tokens * 8 // 10, output_tokens=tokens - tokens * 8 // 10),
        sources=sources or [],
    )


class RecordingSleep:
    def __init__(self) -> None:
        self.delays: list[float] = []

    async def __call__(self, seconds: float) -> None:
        self.delays.append(seconds)


@pytest.fixture
def store() -> InMemoryRunStore:
    return InMemoryRunStore()


@pytest.fixture
def sender() -> RecordingSender:
    return RecordingSender()


@pytest.fixture
def sleep() -> RecordingSleep:
    return RecordingSleep()


@pytest.fixture
def docs() -> FakeDocumentSearch:
    return FakeDocumentSearch([Source(id="doc:1", title="Heat pump market 2025")])


@pytest.fixture
def deps(
    store: InMemoryRunStore, sender: RecordingSender, sleep: RecordingSleep
) -> Callable[..., SupervisorDeps]:
    def build(
        script: Mapping[AgentName, list[AgentResult | Exception]],
        *,
        decisions: tuple[Decision, ...] = (Decision(approved=True, reviewer="vitaliy"),),
        budget: Budget | None = None,
        retry: RetryPolicy | None = None,
    ) -> SupervisorDeps:
        return SupervisorDeps(
            runner=ScriptedRunner(script),
            store=store,
            gate=ScriptedApproval(*decisions),
            sender=sender,
            pricing=PRICING,
            budget=budget or Budget(),
            retry=retry or RetryPolicy(),
            sleep=sleep,
        )

    return build


@pytest.fixture
def question_set(tmp_path: Path) -> list[Question]:
    """15 questions loaded through `load_questions` from a file in the Task 5 format. The real
    file (your Task 5 questions) is only used by the `live` test."""
    path = tmp_path / "questions.json"
    path.write_text(
        json.dumps(
            [
                {"id": f"q{i}", "text": f"Question {i}?", "checklist": [f"fact {i}"]}
                for i in range(15)
            ]
        )
    )
    return load_questions(path)
