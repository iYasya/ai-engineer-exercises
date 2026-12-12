"""Eval set format and the execution-accuracy runner. Implement `load_eval_set`, `rows_match`
and `run_eval`."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel

Difficulty = Literal["single_table", "join", "aggregation", "nested"]


class EvalCase(BaseModel):
    """One line of an eval JSONL file (see `eval/examples.jsonl`)."""

    id: str
    question: str
    reference_sql: str
    difficulty: Difficulty
    ambiguous: bool = False  # the right behaviour is a clarifying question, not SQL


@dataclass(frozen=True, slots=True)
class CaseOutcome:
    case: EvalCase
    correct: bool
    generated_sql: str | None
    error: str | None = None


@dataclass(slots=True)
class EvalReport:
    outcomes: list[CaseOutcome] = field(default_factory=list)

    def accuracy_by_difficulty(self) -> dict[str, float]:
        """Share of correct cases per difficulty; categories with no cases are absent."""
        buckets: dict[str, list[bool]] = defaultdict(list)
        for o in self.outcomes:
            buckets[o.case.difficulty].append(o.correct)
        return {k: sum(v) / len(v) for k, v in buckets.items()}

    def format_table(self) -> str:
        """A plain-text `category | questions | execution_accuracy` table, one row per difficulty
        category (single_table, join, aggregation, nested) plus the number of questions in each."""
        raise NotImplementedError


# Generates SQL for a question; returns None for a clarification.
Generator = Callable[[str], Awaitable[str | None]]
# Runs SQL and returns rows (no guard bypass: use the read-only executor).
Runner = Callable[[str], Awaitable[list[tuple[Any, ...]]]]


def load_eval_set(path: Path) -> list[EvalCase]:
    """Parse a JSONL file. Duplicate ids and malformed lines raise `ValueError` with the line
    number."""
    raise NotImplementedError


def rows_match(
    reference: list[tuple[Any, ...]], generated: list[tuple[Any, ...]], *, ordered: bool
) -> bool:
    """Compare results as multisets of rows (`Decimal` vs `float` and `None` handled
    consistently); respect row order only when `ordered` (the reference SQL has `ORDER BY`)."""
    raise NotImplementedError


async def run_eval(cases: list[EvalCase], generate: Generator, run: Runner) -> EvalReport:
    """For each case: run the reference SQL, generate SQL, run it, compare with `rows_match`.
    A generated query that raises counts as incorrect (error recorded), not as a crash. For an
    `ambiguous` case the answer is correct only if `generate` returned `None`. Cases are
    independent: one failure never stops the run."""
    raise NotImplementedError
