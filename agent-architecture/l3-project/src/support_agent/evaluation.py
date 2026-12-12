"""20 scenarios, repeated runs, and the agent-vs-workflow comparison."""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field

from support_agent.models import AgentState, StopReason


@dataclass(frozen=True, slots=True)
class Scenario:
    name: str
    customer_id: str
    request: str
    expected_status: str  # the correct end state ...
    expected_stop_reason: StopReason | None = None
    expected_executed: list[tuple[str, str]] = field(default_factory=list)  # ... and side effects
    approve: bool | None = None  # what the simulated human answers, if asked


SCENARIOS: list[Scenario] = []  # TODO: 20 scenarios: answers, order lookups, refunds approved and
# rejected, order changes, unresolvable questions (ticket), failing tools, loops.


@dataclass(frozen=True, slots=True)
class Pricing:
    """USD per million tokens. No defaults: fill them from the current price list."""

    input_per_mtok: float
    output_per_mtok: float


def run_cost_usd(state: AgentState, pricing: Pricing) -> float:
    """Cost of one run from `state.input_tokens` / `state.output_tokens`. Zero tokens cost 0."""
    raise NotImplementedError


@dataclass(frozen=True, slots=True)
class EvalReport:
    runs: int
    successes: int
    mean_tokens: float
    mean_cost_usd: float  # average cost per run in USD
    mean_latency_s: float
    p50_latency_s: float
    p95_latency_s: float

    @property
    def success_rate(self) -> float:
        return self.successes / self.runs


MIN_SUCCESS_RATE = 0.8  # criterion 5: correct end state in at least 80% of runs


def meets_threshold(report: EvalReport, minimum: float = MIN_SUCCESS_RATE) -> bool:
    """True when `report.success_rate >= minimum`: 48 of 60 runs passes, 47 of 60 does not."""
    return report.success_rate >= minimum


@dataclass(frozen=True, slots=True)
class RunResult:
    """What one run of a scenario produced: the end state and the critical writes the fresh
    backend recorded (`FakeOrdersApi.executed`)."""

    state: AgentState
    executed: list[tuple[str, str]]


Runner = Callable[[Scenario], Awaitable[RunResult]]
"""Runs one scenario end to end on a fresh backend (agent or fixed workflow), answering any
approval with `scenario.approve`."""


def reached_expected_end_state(
    scenario: Scenario, state: AgentState, executed: list[tuple[str, str]]
) -> bool:
    """True when status, stop reason and the executed critical actions all match the scenario.
    An action executed that the scenario does not expect makes it fail."""
    raise NotImplementedError


def latency_percentile(latencies_s: list[float], q: float) -> float:
    """The `q` percentile (0 < q <= 100) of the latencies, nearest-rank. Raises `ValueError` on an
    empty list or `q` outside the range."""
    raise NotImplementedError


def format_comparison_table(agent: EvalReport, workflow: EvalReport) -> str:
    """The README table as Markdown: one row for the agent and one for the Task 1 fixed workflow,
    columns success rate, average cost per run in $, p50 latency and p95 latency."""
    raise NotImplementedError


async def evaluate(
    runner: Runner, scenarios: list[Scenario], pricing: Pricing, repeats: int = 1
) -> EvalReport:
    """Run each scenario `repeats` times through `runner` (which builds a fresh backend per run),
    judge each `RunResult` with `reached_expected_end_state`, and aggregate tokens, cost
    (`run_cost_usd` with `pricing`) and wall-clock latency (mean, p50, p95 through
    `latency_percentile`). Criterion 5 uses `repeats=3` on the 20 scenarios."""
    raise NotImplementedError
