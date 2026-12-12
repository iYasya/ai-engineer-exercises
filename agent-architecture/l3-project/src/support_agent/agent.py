"""The graph runner: executes nodes, checkpoints after each, pauses at approval, resumes."""

from __future__ import annotations

from dataclasses import dataclass

from support_agent.budget import Budget
from support_agent.checkpoint import Checkpointer
from support_agent.models import AgentState
from support_agent.nodes import Deps


@dataclass(frozen=True, slots=True)
class Decision:
    """The human's answer to a pending critical action."""

    approved: bool
    approver: str


class SupportAgent:
    def __init__(self, deps: Deps, checkpointer: Checkpointer, budget: Budget | None = None):
        self.deps = deps
        self.checkpointer = checkpointer
        self.budget = budget or Budget()

    async def start(self, run_id: str, customer_id: str, request: str) -> AgentState:
        """Create the state, then loop: check limits, run `next_node`, count the step, set
        `next_node` from `route`, checkpoint. Stop when `route` says "end", a limit is hit
        (set `status="stopped"` and the `stop_reason`), or the run pauses for approval.
        A node that raises unexpectedly must not lose the checkpointed progress."""
        raise NotImplementedError

    async def resume(self, run_id: str, decision: Decision | None = None) -> AgentState:
        """Load the last checkpoint and continue from `next_node`, in a new process if need be.
        With `status="awaiting_approval"` a `decision` is required: record it on
        `pending_action`, and a rejection ends the run with "rejected_by_human" without executing
        anything. Resuming a finished run returns it unchanged; an unknown `run_id` raises
        `KeyError`."""
        raise NotImplementedError
