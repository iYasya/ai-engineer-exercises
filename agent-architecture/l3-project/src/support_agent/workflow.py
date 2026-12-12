"""The fixed (non-agentic) baseline for the comparison in the README."""

from __future__ import annotations

from support_agent.models import AgentState
from support_agent.nodes import Deps


async def run_fixed_workflow(deps: Deps, run_id: str, customer_id: str, request: str) -> AgentState:
    """The same task as `SupportAgent` as a hard-coded chain: classify -> retrieve -> (check order)
    -> draft -> ticket if unresolved. No loop, no re-routing. Must record `tokens_used`,
    `input_tokens` and `output_tokens` the same way so cost can be compared. Critical
    actions still need approval: end in "awaiting_approval" rather than executing."""
    raise NotImplementedError
