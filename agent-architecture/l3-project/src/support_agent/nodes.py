"""Graph nodes. Each node takes the state and returns the updated state (it may mutate a copy);
it never decides the next node, `route` does. The model client is a dependency, never created
inside a node."""

from __future__ import annotations

from dataclasses import dataclass

from anthropic import AsyncAnthropic

from support_agent.backends import FakeHelpdesk, FakeOrdersApi, KnowledgeBase
from support_agent.config import AGENT_MODEL, CLASSIFIER_MODEL
from support_agent.models import AgentState


@dataclass
class Deps:
    client: AsyncAnthropic
    kb: KnowledgeBase
    orders: FakeOrdersApi
    helpdesk: FakeHelpdesk
    model: str = AGENT_MODEL  # drafts the reply: quality matters, so Opus (see `config.py`)
    classifier_model: str = CLASSIFIER_MODEL  # bulk, short classification: Haiku


async def classify(state: AgentState, deps: Deps) -> AgentState:
    """Ask `deps.classifier_model` for the `Category` of `state.request` and the order id it names,
    if any (structured output, validated), set `state.category` / `state.order_id` and add the
    tokens used to `state.tokens_used` (and to `input_tokens` / `output_tokens`, as every model
    call does). An unparsable or unknown category becomes "other"."""
    raise NotImplementedError


async def retrieve(state: AgentState, deps: Deps) -> AgentState:
    """RAG step: put the top knowledge-base passages for the request in `state.kb_passages`.
    Empty result is valid (the draft step then cannot claim an answer)."""
    raise NotImplementedError


async def check_order(state: AgentState, deps: Deps) -> AgentState:
    """Look `state.order_id` up through the orders API and store it in `state.order`. The
    customer may only see their own orders; no `order_id` means no lookup. A tool failure is
    recorded in `state.failures` and the run goes on without the order; it must not raise."""
    raise NotImplementedError


async def draft_reply(state: AgentState, deps: Deps) -> AgentState:
    """Ask `deps.model` for a reply grounded in `kb_passages` and `order`; set `state.reply`.
    Must say it cannot answer (and leave the issue unresolved) when there is no grounding."""
    raise NotImplementedError


async def request_approval(state: AgentState, deps: Deps) -> AgentState:
    """For a refund / order change, set `pending_action` and `status="awaiting_approval"`.
    This is the interrupt: nothing is executed here and the run is checkpointed and paused."""
    raise NotImplementedError


async def execute_action(state: AgentState, deps: Deps) -> AgentState:
    """Run `pending_action` through the orders API only if `approved is True`, else raise
    `PermissionError`. An API failure is recorded in `failures`, not raised."""
    raise NotImplementedError


async def create_ticket(state: AgentState, deps: Deps) -> AgentState:
    """Create a helpdesk ticket summarising the request and what was tried; set `ticket_id`."""
    raise NotImplementedError


def route(state: AgentState) -> str:
    """The conditional edge: the name of the node to run after the one that just finished, or
    "end". Encodes the whole graph topology (e.g. classify -> retrieve -> check_order ->
    draft_reply, critical categories -> request_approval -> execute_action, unresolved ->
    create_ticket). Pure function of the state."""
    raise NotImplementedError
