"""Working test infrastructure: a small seeded log set with an explicit test price table
(numbers are for tests only)."""

from __future__ import annotations

import pytest

from unit_economics.budget import BudgetPolicy, InMemoryBudgetStore
from unit_economics.credits import FakeMeterSink
from unit_economics.margin import Plan
from unit_economics.models import Component, LogEntry, TaskOutcome
from unit_economics.pricing import ModelPrice, PriceTable

MONTH = "2026-01"


@pytest.fixture
def prices() -> PriceTable:
    return PriceTable(
        models={
            "big": ModelPrice(
                input_per_mtok=10.0,
                output_per_mtok=50.0,
                cached_input_per_mtok=1.0,
                cache_write_per_mtok=12.5,
            ),
            "small": ModelPrice(
                input_per_mtok=1.0,
                output_per_mtok=5.0,
                cached_input_per_mtok=0.1,
                cache_write_per_mtok=1.25,
            ),
        }
    )


@pytest.fixture
def logs() -> tuple[list[LogEntry], list[TaskOutcome]]:
    """t1 succeeds after one retry (2 LLM calls + retrieval), t2 fails (1 call), t3 succeeds
    with human review."""

    def llm(task: str, user: str, attempt: int = 1) -> LogEntry:
        return LogEntry(
            task_id=task, user_id=user, plan="pro", month=MONTH, component=Component.LLM,
            attempt=attempt, model="big", input_tokens=1000, output_tokens=200,
        )  # fmt: skip

    def other(task: str, user: str, component: Component, usd: float) -> LogEntry:
        return LogEntry(
            task_id=task, user_id=user, plan="pro", month=MONTH, component=component, cost_usd=usd
        )

    entries = [
        llm("t1", "u1"), llm("t1", "u1", attempt=2), other("t1", "u1", Component.RETRIEVAL, 0.002),
        llm("t2", "u2"),
        llm("t3", "u2"), other("t3", "u2", Component.HUMAN_REVIEW, 0.5),
    ]  # fmt: skip
    outcomes = [
        TaskOutcome(task_id="t1", successful=True),
        TaskOutcome(task_id="t2", successful=False),
        TaskOutcome(task_id="t3", successful=True),
    ]
    return entries, outcomes


@pytest.fixture
def plan() -> Plan:
    return Plan(name="pro", seat_price_usd_per_month=20.0)


@pytest.fixture
def policy() -> BudgetPolicy:
    return BudgetPolicy(
        monthly_limit_usd=10.0,
        plan_monthly_limit_usd=100.0,
        default_model="big",
        fallback_model="small",
        upgrade_offer="Upgrade to Team for a higher monthly budget.",
    )


@pytest.fixture
def store() -> InMemoryBudgetStore:
    return InMemoryBudgetStore()


@pytest.fixture
def sink() -> FakeMeterSink:
    return FakeMeterSink()
