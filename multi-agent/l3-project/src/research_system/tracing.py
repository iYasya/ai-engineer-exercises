"""Execution trace: the agent tree with tool calls, tokens and cost per agent."""

from __future__ import annotations

from pydantic import BaseModel, Field

from research_system.models import AgentName, RunState, StepStatus, ToolCall, Usage


class TraceNode(BaseModel):
    step_key: str
    agent: AgentName
    depth: int
    status: StepStatus
    attempts: int
    usage: Usage  # this agent only, every attempt (`StepRecord.usage`)
    cost_usd: float
    tool_calls: list[ToolCall] = Field(default_factory=list)
    children: list[TraceNode] = Field(default_factory=list)


class ExecutionTrace(BaseModel):
    run_id: str
    roots: list[TraceNode]
    total_usage: Usage  # equals the sum over all nodes
    total_cost_usd: float
    approved_by: str | None = None  # who approved sending; None until sent


def build_trace(state: RunState) -> ExecutionTrace:
    """Build the tree from `state.steps` using `parent_key` (children in execution order).
    Totals equal the sum over nodes. Pure function of the state, so it works for a resumed or
    partial run too. A step whose parent is missing is an error (`ValueError`)."""
    raise NotImplementedError


def render_tree(trace: ExecutionTrace) -> str:
    """Human-readable indented tree, one line per agent: name, status, tokens, cost, and one
    nested line per tool call."""
    raise NotImplementedError
