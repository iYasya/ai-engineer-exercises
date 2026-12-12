"""Deterministic fakes: seeded retriever and claims system, a scripted model with simulated
latency, and a fake clock. Tests never touch the network or sleep."""

from __future__ import annotations

import pytest

from solution_design.slice import PolicyPassage


class FakeRetriever:
    def __init__(self, passages: list[PolicyPassage]) -> None:
        self.passages = passages
        self.queries: list[tuple[str, list[str], int]] = []

    async def search(self, query: str, policy_ids: list[str], top_k: int) -> list[PolicyPassage]:
        self.queries.append((query, policy_ids, top_k))
        hits = [p for p in self.passages if p.policy_id in policy_ids]
        return sorted(hits, key=lambda p: p.score, reverse=True)[:top_k]


class FakeClaimsSystem:
    def __init__(self, histories: dict[str, str]) -> None:
        self.histories = histories

    async def case_history(self, claim_id: str) -> str:
        return self.histories[claim_id]


class ScriptedLlm:
    def __init__(self, text: str = "ok [P-1]", input_tokens: int = 100, output_tokens: int = 20):
        self.text = text
        self.usage = (input_tokens, output_tokens)
        self.calls: list[tuple[str, str]] = []

    async def generate(self, system: str, prompt: str) -> tuple[str, int, int]:
        self.calls.append((system, prompt))
        return self.text, *self.usage


class FakeClock:
    """Monotonic clock that only moves when a fake call advances it."""

    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        self.now += seconds


@pytest.fixture
def retriever() -> FakeRetriever:
    return FakeRetriever(
        [
            PolicyPassage("P-1", "Water damage from burst pipes is covered.", 0.9),
            PolicyPassage("P-2", "Flood damage is excluded.", 0.7),
            PolicyPassage("P-1", "Deductible is 500 USD.", 0.2),
        ]
    )


@pytest.fixture
def claims() -> FakeClaimsSystem:
    return FakeClaimsSystem({"C-1": "Opened 2026-01-05, burst pipe, kitchen."})


@pytest.fixture
def llm() -> ScriptedLlm:
    return ScriptedLlm()


@pytest.fixture
def clock() -> FakeClock:
    return FakeClock()
