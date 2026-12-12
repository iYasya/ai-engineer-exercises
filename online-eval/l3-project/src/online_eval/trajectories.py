"""Agent trajectory checks on production traces (the agent task of the skill)."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class ToolCall:
    name: str
    arguments: str


@dataclass(frozen=True)
class AgentRun:
    run_id: str
    agent_version: str
    calls: tuple[ToolCall, ...]


@dataclass(frozen=True)
class TrajectoryIssues:
    run_id: str
    wrong_tool: bool
    redundant_steps: int
    repeated_calls: int
    unauthorised: bool

    @property
    def problematic(self) -> bool:
        return (
            self.wrong_tool
            or self.redundant_steps > 0
            or self.repeated_calls > 0
            or self.unauthorised
        )


def check_trajectory(
    run: AgentRun, expected_tools: frozenset[str], allowed_tools: frozenset[str]
) -> TrajectoryIssues:
    """`wrong_tool`: no expected tool was called. `repeated_calls`: identical (name, arguments)
    calls beyond the first. `unauthorised`: a call to a tool outside `allowed_tools`.
    `redundant_steps`: calls that are neither expected nor repeats of an expected call."""
    raise NotImplementedError


def problematic_share_by_version(
    runs: Sequence[AgentRun], expected_tools: frozenset[str], allowed_tools: frozenset[str]
) -> dict[str, float]:
    """Share of problematic runs per `agent_version`. No runs: empty dict."""
    raise NotImplementedError
