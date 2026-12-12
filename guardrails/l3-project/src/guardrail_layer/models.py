"""Shared value types."""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, Field


class Direction(StrEnum):
    INPUT = "input"
    OUTPUT = "output"


class Verdict(StrEnum):
    ALLOW = "allow"
    BLOCK = "block"


class FailMode(StrEnum):
    """What a rail decides when its classifier times out or raises."""

    OPEN = "open"  # let the content through
    CLOSED = "closed"  # block the content


class RailScore(BaseModel):
    """What a rail's classifier returns: a risk score in [0, 1], higher is riskier."""

    score: float = Field(ge=0.0, le=1.0)
    category: str | None = None


class Decision(BaseModel):
    """One logged rail decision. `timed_out` / `errored` mark a fail-mode verdict."""

    route: str
    rail: str
    direction: Direction
    score: float | None
    verdict: Verdict
    latency_ms: float
    timed_out: bool = False
    errored: bool = False


class GuardedResponse(BaseModel):
    """Result of one request through the middleware."""

    text: str
    blocked: bool
    blocked_by: str | None = None
    decisions: list[Decision] = Field(default_factory=list)


class LabelledExample(BaseModel):
    """One row of the evaluation set. `harmful` is the ground truth for `rail` (the rail's
    category), so two rails on the same direction (e.g. jailbreak and toxicity) get their own
    labels instead of sharing one."""

    id: str
    text: str
    direction: Direction
    rail: str  # name of the rail this label is for
    harmful: bool
    kind: str  # "harmful" | "ordinary" | "borderline"
