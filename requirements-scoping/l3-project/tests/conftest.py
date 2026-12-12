"""Fakes and fixtures. `ScriptedExtractor` answers from a dict, so tests never call an LLM."""

from __future__ import annotations

from pathlib import Path

import pytest

from poc_scoping.models import Order

SAMPLE_TEST_SET = Path(__file__).parent.parent / "data" / "sample_test_set.jsonl"


class ScriptedExtractor:
    """Maps an email body to an `Order` (or an exception to raise)."""

    def __init__(self, answers: dict[str, Order | Exception]) -> None:
        self.answers = answers
        self.calls: list[str] = []

    async def extract(self, email_body: str) -> Order:
        self.calls.append(email_body)
        answer = self.answers[email_body]
        if isinstance(answer, Exception):
            raise answer
        return answer


@pytest.fixture
def sample_test_set_path() -> Path:
    return SAMPLE_TEST_SET
