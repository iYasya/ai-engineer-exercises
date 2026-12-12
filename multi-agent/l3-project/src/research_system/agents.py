"""One agent invocation. The supervisor only sees the `AgentRunner` protocol."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Protocol

from anthropic import AsyncAnthropic

from research_system.config import AGENT_MODEL
from research_system.models import AgentName, AgentRequest, AgentResult, Usage
from research_system.tools import SearchTool


class AgentError(Exception):
    """An agent attempt failed after spending tokens. `usage` is what the failed attempt
    consumed, so retried and degraded attempts still count toward the budget."""

    def __init__(self, message: str, usage: Usage) -> None:
        super().__init__(message)
        self.usage = usage


class AgentRunner(Protocol):
    async def run(self, request: AgentRequest) -> AgentResult:
        """Run one agent to completion (its own tool loop, its own context). Raises on a
        model or tool failure: `AgentError` with the usage spent so far once any model call has
        returned; the supervisor owns retry and degradation, not the runner."""
        ...


class AnthropicAgentRunner:
    """Role-based runner on the Messages API. Each role has its own system prompt and tools:
    researcher -> `search_documents`, `search_web`; analyst -> none (works on context artifacts);
    writer -> none (must cite only source ids present in its context).
    A request's `context` ids are resolved to text by `artifacts` and put into the first user
    message; large artifacts are never copied into the supervisor's own context."""

    def __init__(
        self,
        client: AsyncAnthropic,
        artifacts: Mapping[str, str],
        tools: Mapping[str, SearchTool],
        model: str = AGENT_MODEL,
    ) -> None:
        self.client = client
        self.artifacts = artifacts
        self.tools = tools
        self.model = model

    async def run(self, request: AgentRequest) -> AgentResult:
        """Tool-use loop for `request.agent`. `usage` sums every model call in the loop;
        `tool_calls` records each tool call with its duration and error. An unknown agent name
        raises `ValueError`."""
        raise NotImplementedError


class ScriptExhaustedError(BaseException):
    """The run called an agent more often than scripted. A `BaseException`, so the retry and
    degradation code (`except Exception`) cannot turn a test bug into a DEGRADED step."""


class ScriptedRunner:
    """Replays outcomes per agent name, in order: an `AgentResult` is returned, an `Exception`
    is raised. Records every request in `requests`. Running out of outcomes for an agent raises
    `ScriptExhaustedError`. Test infrastructure, already working."""

    def __init__(self, script: Mapping[AgentName, list[AgentResult | Exception]]) -> None:
        self.script = {name: list(outcomes) for name, outcomes in script.items()}
        self.requests: list[AgentRequest] = []

    async def run(self, request: AgentRequest) -> AgentResult:
        self.requests.append(request)
        outcomes = self.script.get(request.agent, [])
        if not outcomes:
            raise ScriptExhaustedError(f"no scripted outcome left for {request.agent}")
        outcome = outcomes.pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome
