"""One trace per gateway call. Implement `LoggingTracer`."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from llm_gateway.models import TokenUsage


@dataclass(frozen=True, slots=True)
class AttemptTrace:
    provider: str
    model: str
    attempt: int  # 0-based within the route
    outcome: str  # "ok" | error class name
    latency_ms: float
    request_id: str | None = None


@dataclass(frozen=True, slots=True)
class CallTrace:
    call_id: str
    mode: str  # "complete" | "stream"
    prompt_version: str | None
    outcome: str  # "ok" | error class name
    latency_ms: float  # whole call, retries and fallbacks included
    usage: TokenUsage | None
    fallback: bool
    attempts: list[AttemptTrace] = field(default_factory=list)
    provider: str | None = None  # the route that served the call
    model: str | None = None
    request_id: str | None = None  # the provider's request id of the serving attempt


class Tracer(Protocol):
    def record(self, trace: CallTrace) -> None: ...


class LoggingTracer:
    """Writes each `CallTrace` as one structured (JSON) log line."""

    def record(self, trace: CallTrace) -> None:
        raise NotImplementedError
