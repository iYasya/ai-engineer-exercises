"""Multi-agent vs single-agent baseline on the same questions (the README's justification)."""

from __future__ import annotations

import time
from collections.abc import Awaitable, Callable, Mapping
from dataclasses import dataclass
from pathlib import Path

from anthropic import AsyncAnthropic

from research_system.budget import Pricing
from research_system.config import AGENT_MODEL
from research_system.models import Report, Usage
from research_system.supervisor import Supervisor
from research_system.tools import SearchTool


@dataclass(frozen=True, slots=True)
class Question:
    id: str
    text: str
    reference_facts: list[str]  # the Task 5 checklist points a good answer must cover


def load_questions(path: Path) -> list[Question]:
    """Load the Task 5 questions file: a JSON list of `{"id": str, "text": str, "checklist":
    [str, ...]}` objects (each `checklist` becomes `reference_facts`), in file order. Raises
    `FileNotFoundError` for a missing file and `ValueError` for a wrong shape or an empty
    checklist."""
    raise NotImplementedError


@dataclass(frozen=True, slots=True)
class Outcome:
    question_id: str
    report: Report
    usage: Usage
    cost_usd: float
    latency_s: float


@dataclass(frozen=True, slots=True)
class SystemSummary:
    name: str
    mean_quality: float  # 0..1
    mean_tokens: float
    mean_cost_usd: float
    p50_latency_s: float
    p95_latency_s: float


System = Callable[[Question], Awaitable[Outcome]]


def supervisor_system(
    supervisor: Supervisor, pricing: Pricing, clock: Callable[[], float] = time.perf_counter
) -> System:
    """Wrap the multi-agent system as a `System`: one run per question (run id derived from
    `question.id`), the `Outcome` built from the final state (report, usage and cost summed over
    `steps`, wall-clock latency from `clock`). The supervisor's gate must auto-approve here."""
    raise NotImplementedError


class SingleAgentBaseline:
    """The single-agent baseline: one model with the same search tools that researches,
    analyses and writes the cited report in one tool-use loop, no supervisor, no delegation.
    Same model, tools and prices as the multi-agent system, so the comparison is fair."""

    def __init__(
        self,
        client: AsyncAnthropic,
        tools: Mapping[str, SearchTool],
        pricing: Pricing,
        model: str = AGENT_MODEL,
        clock: Callable[[], float] = time.perf_counter,
    ) -> None:
        self.client = client
        self.tools = tools
        self.pricing = pricing
        self.model = model
        self.clock = clock

    async def __call__(self, question: Question) -> Outcome:
        """Answer one question; `usage` sums every model call, `cost_usd` uses `pricing`,
        `latency_s` is measured with `clock`. `report.source_ids` only names sources the
        tools returned."""
        raise NotImplementedError


def quality_score(report: Report, question: Question) -> float:
    """Quality as in Task 5: the share of checklist points (`reference_facts`) covered by the
    report (found case-insensitively) that also have a source reference. Empty `reference_facts`
    -> `ValueError`. Swap in an LLM judge later if you want, but keep this deterministic version
    for tests."""
    raise NotImplementedError


def summarise(name: str, outcomes: list[Outcome], questions: list[Question]) -> SystemSummary:
    """Aggregate per-question outcomes. Every question must have exactly one outcome
    (`ValueError` otherwise). Percentiles use the nearest-rank method."""
    raise NotImplementedError


async def compare(
    questions: list[Question], multi_agent: System, baseline: System
) -> tuple[SystemSummary, SystemSummary]:
    """Run both systems on every question (concurrency is your choice, results are ordered by
    question) and summarise each. Fewer than 15 questions -> `ValueError`: the README claim
    needs that many."""
    raise NotImplementedError
