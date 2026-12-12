"""Working fixtures: a small dataset, answer builders, run versions. No network, no sleeping."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from rag_eval.fakes import FakeJudge, InMemoryTraceSink
from rag_eval.models import Dataset, EvalCase, RagAnswer, RetrievedChunk, RunVersions

TODO = "TODO: write this test"


def make_cases() -> list[EvalCase]:
    answerable = [
        EvalCase(
            id=f"q{i}",
            question=f"What is fact {i}?",
            expected_answer=f"Fact {i}",
            relevant_sources=[f"doc{i}.md"],
        )
        for i in range(8)
    ]
    negative = [
        EvalCase(id=f"n{i}", question=f"Unknown thing {i}?", answerable=False) for i in range(2)
    ]
    return answerable + negative


def good_answer(case: EvalCase) -> RagAnswer:
    """Retrieves the relevant source first and answers with the expected text."""
    return RagAnswer(
        answer=case.expected_answer or "I don't know",
        refused=not case.answerable,
        retrieved=[
            RetrievedChunk(source=src, text=case.expected_answer or "")
            for src in case.relevant_sources
        ]
        or [RetrievedChunk(source="noise.md", text="unrelated")],
        input_tokens=100,
        output_tokens=20,
        cost_usd=0.001,
        latency_s=0.5,
    )


@pytest.fixture
def cases() -> list[EvalCase]:
    return make_cases()


@pytest.fixture
def dataset(cases: list[EvalCase]) -> Dataset:
    return Dataset(version="v-test", cases=cases)


@pytest.fixture
def versions() -> RunVersions:
    return RunVersions(
        git_sha="abc123",
        dataset="v-test",
        prompt="p1",
        model="m1",
        judge="fake-judge-1",
        pipeline="dense",
    )


@pytest.fixture
def judge() -> FakeJudge:
    return FakeJudge()


@pytest.fixture
def sink() -> InMemoryTraceSink:
    return InMemoryTraceSink()


@pytest.fixture
def now() -> Callable[[], str]:
    """A frozen clock for `run_eval(now=...)`."""
    return lambda: "2026-01-01T00:00:00Z"


@pytest.fixture
def runs_dir(tmp_path: Path) -> Path:
    path = tmp_path / "runs"
    path.mkdir()
    return path
