"""Shared, serialisable state. `AgentState` is what a checkpointer stores after every node."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field

Category = Literal["order_status", "refund", "order_change", "product_question", "other"]
RunStatus = Literal["running", "awaiting_approval", "completed", "stopped"]
StopReason = Literal[
    "answered",  # reply drafted, issue resolved
    "ticket_created",  # not resolved, handed to a human through a support ticket
    "rejected_by_human",  # the approver said no to a critical action
    "step_limit",
    "token_limit",
    "stuck",  # the same node/call with the same arguments repeated too often
]
CriticalKind = Literal["refund", "change_order"]


class PendingAction(BaseModel):
    """A critical action waiting for human approval. Never executed before `approved`."""

    kind: CriticalKind
    order_id: str
    params: dict[str, Any] = Field(default_factory=dict)  # e.g. {"amount": "35.50"}
    approved: bool | None = None  # None = undecided


class ToolFailure(BaseModel):
    node: str
    tool: str
    message: str


class AgentState(BaseModel):
    """The whole run, JSON-serialisable (`model_dump_json`) so it can be stored and resumed."""

    run_id: str
    customer_id: str
    request: str
    status: RunStatus = "running"
    stop_reason: StopReason | None = None  # set exactly when status is completed/stopped
    next_node: str = "classify"  # the node a resume continues from
    step: int = 0
    tokens_used: int = 0  # input + output over every model call; the budget counts this
    input_tokens: int = 0  # kept apart because they are priced differently (cost comparison)
    output_tokens: int = 0
    category: Category | None = None
    order_id: str | None = None  # extracted from the request by `classify`, if it names one
    kb_passages: list[str] = Field(default_factory=list)
    order: dict[str, Any] | None = None
    reply: str | None = None
    ticket_id: str | None = None
    pending_action: PendingAction | None = None
    call_log: list[str] = Field(default_factory=list)  # "<node>:<canonical args>" for loop control
    failures: list[ToolFailure] = Field(default_factory=list)
