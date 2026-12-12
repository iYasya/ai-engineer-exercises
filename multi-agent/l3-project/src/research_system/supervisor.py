"""The supervisor: plans, delegates, enforces limits, persists, asks for approval."""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field

from research_system.agents import AgentRunner
from research_system.approval import ApprovalGate, ReportSender
from research_system.budget import Budget, Pricing
from research_system.models import RunState
from research_system.resilience import RetryPolicy
from research_system.store import RunStore
from research_system.tracing import ExecutionTrace


@dataclass
class SupervisorDeps:
    runner: AgentRunner
    store: RunStore
    gate: ApprovalGate
    sender: ReportSender
    pricing: Pricing
    budget: Budget = field(default_factory=Budget)
    retry: RetryPolicy = field(default_factory=RetryPolicy)
    sleep: Callable[[float], Awaitable[None]] = asyncio.sleep


class Supervisor:
    """Plan -> researcher(s) -> analyst -> writer -> approval -> send.

    Every agent invocation goes through `check_budget`, `resilience.invoke`, and is followed by
    `store.save`. A step key makes the order deterministic and idempotent for resume."""

    def __init__(self, deps: SupervisorDeps) -> None:
        self.deps = deps

    async def run(self, run_id: str, question: str) -> RunState:
        """Start a run (or continue it when `run_id` is already saved: same as `resume`).
        Researchers for independent subtopics may run concurrently with `asyncio`; the saved
        state must stay consistent. Delegations requested by an agent are executed as child
        steps, subject to the depth limit. When a budget is exhausted: stop delegating, ask
        the writer (if budget allows) or assemble from what exists into a
        `Report(partial=True, partial_reason=...)` and set `stop_reason`; that flagged partial
        report goes through approval like a full one. Then save AWAITING_APPROVAL, ask the
        gate, and call the sender only when approved (save `approved_by`, then SENT); a
        rejection ends in REJECTED and nothing is sent."""
        raise NotImplementedError

    async def resume(self, run_id: str) -> RunState:
        """Continue an unfinished run from its saved state without repeating a completed step
        (same step key, status DONE or DEGRADED). A run already SENT or REJECTED is returned
        unchanged and never re-sent. A run saved as AWAITING_APPROVAL asks the gate again but
        does not re-run any agent. Unknown run -> `KeyError`."""
        raise NotImplementedError

    async def trace(self, run_id: str) -> ExecutionTrace:
        """`build_trace` over the saved state, with `approved_by` from `RunState.approved_by`."""
        raise NotImplementedError
