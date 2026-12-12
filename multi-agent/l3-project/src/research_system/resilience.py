"""Retry and degradation around one agent invocation."""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable
from dataclasses import dataclass

from research_system.agents import AgentRunner
from research_system.models import AgentRequest, AgentResult, StepStatus, Usage


@dataclass(frozen=True, slots=True)
class RetryPolicy:
    max_attempts: int = 3
    timeout_s: float = 60.0  # per attempt
    backoff_base_s: float = 0.5  # delay = base * 2**(attempt - 1)


@dataclass(frozen=True, slots=True)
class Invocation:
    """What `invoke` returns instead of raising."""

    status: StepStatus  # DONE, DEGRADED or FAILED
    attempts: int
    result: AgentResult | None  # the agent's result (usage, tool calls, sources), or a fallback
    # result with zero usage when degraded; None when FAILED
    error: str | None
    usage: Usage  # summed over every attempt: the result's usage plus `AgentError.usage` of
    # each failed attempt (a timed-out attempt counts as zero: document that gap)


async def invoke(
    runner: AgentRunner,
    request: AgentRequest,
    policy: RetryPolicy,
    *,
    sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
) -> Invocation:
    """Run the agent, enforcing `timeout_s` per attempt and retrying errors and timeouts with
    exponential backoff (the `sleep` is injectable so tests do not wait). Never raises for an
    agent failure. After the last attempt: a failure of `researcher` or `analyst` is DEGRADED
    (the run continues without that output and the gap is recorded for the writer to mention);
    a failure of `writer` is FAILED (there is no report without it). Decide and document what
    happens with `asyncio.CancelledError` (it must not be swallowed)."""
    raise NotImplementedError
