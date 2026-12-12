"""Fixtures are real: fakes from `preference_tuning.testing` and a tiny seeded prompt set."""

from __future__ import annotations

import pytest

from preference_tuning.models import Message
from preference_tuning.testing import (
    FakeDpoBackend,
    FakeGenerator,
    FakeJudge,
    FakeScorer,
    InMemoryTracker,
)

TODO = "TODO: write this test"


def user(text: str) -> list[Message]:
    return [Message(role="user", content=text)]


@pytest.fixture
def prompts() -> list[tuple[str, list[Message]]]:
    return [(f"p{i}", user(f"question {i}")) for i in range(3)]


@pytest.fixture
def generator() -> FakeGenerator:
    return FakeGenerator(
        {f"question {i}": ["a", "bb", "ccc", "dddd"] for i in range(3)}, model_id="fake-sft"
    )


@pytest.fixture
def scorer() -> FakeScorer:
    return FakeScorer()


@pytest.fixture
def judge() -> FakeJudge:
    return FakeJudge()


@pytest.fixture
def tracker() -> InMemoryTracker:
    return InMemoryTracker()


@pytest.fixture
def dpo_backend() -> FakeDpoBackend:
    return FakeDpoBackend(
        [
            {"loss": 0.69, "rewards/margins": 0.0, "rewards/accuracies": 0.5},
            {"loss": 0.61, "rewards/margins": 0.4, "rewards/accuracies": 0.7},
        ]
    )
