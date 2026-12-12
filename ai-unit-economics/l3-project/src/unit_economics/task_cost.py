"""Cost of a successful task from call logs, broken down by component."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from pathlib import Path

from pydantic import BaseModel

from unit_economics.models import Component, LogEntry, TaskOutcome
from unit_economics.pricing import PriceTable


class CostReport(BaseModel):
    total_usd: float
    by_component: dict[Component, float]
    n_calls: int  # LLM calls only, retries included
    n_tasks: int
    n_successful_tasks: int
    cost_per_call_usd: float
    cost_per_successful_task_usd: float


def load_logs(path: Path) -> tuple[list[LogEntry], list[TaskOutcome]]:
    """Read a JSONL file of call logs and outcomes (shape is yours to define; document it).

    Raises `ValueError` with the line number on a malformed line.
    """
    raise NotImplementedError


def build_cost_report(
    entries: Sequence[LogEntry], outcomes: Sequence[TaskOutcome], prices: PriceTable
) -> CostReport:
    """Total spend / successful tasks next to spend / calls.

    All spend counts, including retries and tasks that failed. Raises `ValueError` if there are
    no successful tasks (the ratio is undefined); an entry whose task has no outcome is an error.
    """
    raise NotImplementedError


def top_cost_drivers(report: CostReport, n: int = 2) -> list[tuple[Component, float]]:
    """The `n` components with the largest share of total spend: (component, share in 0..1),
    largest first; ties broken by component value for determinism."""
    raise NotImplementedError


def explain_gap(report: CostReport) -> str:
    """Plain-English explanation of why cost per successful task exceeds cost per call
    (multiple calls per task, retries, failed tasks, non-LLM components). Must cite the numbers."""
    raise NotImplementedError


def group_entries_by_task(entries: Iterable[LogEntry]) -> dict[str, list[LogEntry]]:
    """Entries grouped by `task_id`, input order preserved inside each group."""
    raise NotImplementedError
