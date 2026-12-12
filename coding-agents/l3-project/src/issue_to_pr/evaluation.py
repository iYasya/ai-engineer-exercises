"""The eval harness: hidden tests, repeated runs, pass@k, pass^k and cost per solved task.

The eval is 20 tasks x 5 attempts. The agent model is `AgentConfig.model` (default
`claude-opus-5-5`, the main agent role where quality matters); no model is named here.
"""

from __future__ import annotations

from collections.abc import Awaitable, Callable, Sequence
from dataclasses import dataclass
from typing import Protocol

from issue_to_pr.models import AgentResult, Grade, RunRecord, Task


class HiddenTestRunner(Protocol):
    """Runs the hidden tests against the agent's branch. The agent never sees them."""

    async def grade(self, task: Task, result: AgentResult) -> Grade:
        """Check `result.commit_sha` out in `result.workdir`, add the hidden tests from
        `task.hidden_tests_path` there only now (after the agent finished), run them and the
        repository's own tests. Not solved if there is no commit or no workdir."""
        ...


AgentRun = Callable[[Task], Awaitable[AgentResult]]


def pass_at_k(successes: int, n: int, k: int) -> float:
    """Unbiased pass@k for one task with `successes` correct out of `n` attempts:
    `1 - C(n - successes, k) / C(n, k)`. Raise `ValueError` if `k > n`, `n < 1`, `k < 1` or
    `successes` is outside `0..n`."""
    raise NotImplementedError


def pass_hat_k(successes: int, n: int, k: int) -> float:
    """pass^k, the chance that all `k` attempts succeed: `C(successes, k) / C(n, k)`. Same
    validation as `pass_at_k`. Always `<= pass_at_k`; the gap is the unreliability."""
    raise NotImplementedError


@dataclass(frozen=True, slots=True)
class EvalSummary:
    tasks: int
    attempts_per_task: int
    solve_rate: float  # mean pass@1 over tasks
    pass_at_k: float
    pass_hat_k: float
    k: int
    cost_per_solved_usd: float | None  # None when nothing was solved
    median_duration_s: float  # median over tasks of the task's mean attempt duration


async def run_eval(
    tasks: Sequence[Task],
    run_agent: AgentRun,
    grader: HiddenTestRunner,
    *,
    attempts: int = 5,
    concurrency: int = 4,
) -> list[RunRecord]:
    """Run every task `attempts` times (bounded by `concurrency`) and grade each result with the
    hidden tests. Every unsolved record gets `failure` from
    `report.classify_failure(record, other_tests_broken=grade.broke_other_tests)`. A crash in
    one attempt becomes an unsolved `RunRecord` with `stop_reason="error"`; it never aborts the
    eval. Records come back ordered by (task_id, attempt)."""
    raise NotImplementedError


def summarize(records: Sequence[RunRecord], *, k: int) -> EvalSummary:
    """Aggregate records into an `EvalSummary`. Cost per solved task is total cost of ALL attempts
    (failed ones included) divided by the number of solved attempts. Raise `ValueError` on empty
    input or tasks with unequal attempt counts."""
    raise NotImplementedError
