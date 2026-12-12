"""Shared data types. Everything in `RunState` must round-trip through JSON (it is persisted)."""

from __future__ import annotations

from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, Field

AgentName = Literal["supervisor", "researcher", "analyst", "writer"]


class Usage(BaseModel):
    input_tokens: int = 0
    output_tokens: int = 0
    web_searches: int = 0  # `usage.server_tool_use.web_search_requests`, billed per search

    @property
    def total(self) -> int:
        return self.input_tokens + self.output_tokens


class Source(BaseModel):
    """A document or web page the report may cite."""

    id: str  # stable, e.g. "doc:42" or "web:<sha1 of url>"
    title: str
    url: str | None = None


class ToolCall(BaseModel):
    tool: str  # "search_documents" | "search_web" | ...
    arguments: dict[str, object]
    duration_s: float = 0.0
    error: str | None = None


class AgentRequest(BaseModel):
    run_id: str
    agent: AgentName
    depth: int  # supervisor = 0, its direct delegates = 1
    instruction: str
    context: list[str] = Field(default_factory=list)  # artifact ids from earlier steps


class AgentResult(BaseModel):
    text: str
    usage: Usage
    tool_calls: list[ToolCall] = Field(default_factory=list)
    sources: list[Source] = Field(default_factory=list)
    delegations: list[AgentRequest] = Field(default_factory=list)  # sub-delegation asked for


class StepStatus(StrEnum):
    DONE = "done"
    DEGRADED = "degraded"  # retries exhausted, a fallback result was used
    FAILED = "failed"


class StepRecord(BaseModel):
    """One executed agent invocation. `key` identifies it for resume: a step whose key is in
    `RunState.steps` with status DONE/DEGRADED must never be executed again."""

    key: str  # deterministic from (agent, instruction, parent key), not a random id
    parent_key: str | None
    agent: AgentName
    depth: int
    status: StepStatus
    attempts: int
    result: AgentResult | None
    usage: Usage = Field(default_factory=Usage)  # every attempt, failed ones included
    cost_usd: float = 0.0  # cost of `usage`
    error: str | None = None


class RunStatus(StrEnum):
    RUNNING = "running"
    AWAITING_APPROVAL = "awaiting_approval"
    SENT = "sent"
    REJECTED = "rejected"
    FAILED = "failed"


class StopReason(StrEnum):
    STEP_LIMIT = "step_limit"
    TOKEN_LIMIT = "token_limit"
    COST_LIMIT = "cost_limit"
    DEPTH_LIMIT = "depth_limit"


class Report(BaseModel):
    markdown: str
    source_ids: list[str] = Field(default_factory=list)  # every id must exist in the run's sources
    partial: bool = False
    partial_reason: StopReason | None = None


class RunState(BaseModel):
    run_id: str
    question: str
    status: RunStatus = RunStatus.RUNNING
    steps: list[StepRecord] = Field(default_factory=list)
    report: Report | None = None
    stop_reason: StopReason | None = None  # set when a budget ran out (the report is partial)
    approved_by: str | None = None  # the reviewer of the approving `Decision`, saved before send
