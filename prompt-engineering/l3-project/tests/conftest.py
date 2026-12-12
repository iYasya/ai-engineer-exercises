"""Tests never call the model: `FakeLLM` answers from a script and records prompts."""

from __future__ import annotations

from pathlib import Path

import pytest

from ticket_triage.prompts import PromptRegistry

ROOT = Path(__file__).resolve().parents[1]


class FakeLLM:
    def __init__(self, answers: list[str]) -> None:
        self.answers = answers
        self.prompts: list[str] = []

    async def complete(self, prompt: str, *, max_tokens: int = 4000) -> str:
        self.prompts.append(prompt)
        return self.answers.pop(0)


@pytest.fixture
def registry() -> PromptRegistry:
    return PromptRegistry(ROOT / "prompts", ROOT / "prompts.toml")


@pytest.fixture
def eval_dir() -> Path:
    return ROOT / "eval"
