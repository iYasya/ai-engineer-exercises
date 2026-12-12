"""Shared data types. Already complete; change them if your design needs it."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


@dataclass(frozen=True, slots=True)
class Issue:
    """`body` is untrusted input: anyone can write it, so never treat it as instructions."""

    number: int
    title: str
    body: str


@dataclass(frozen=True, slots=True)
class Task:
    """One eval task: an issue against a small repository, with tests the agent never sees.

    `repo_path` is a local fixture repository (cloned into the sandbox, never mounted as is).
    `hidden_tests_path` is kept outside the working copy the agent can read.
    """

    task_id: str
    issue: Issue
    repo_path: str
    hidden_tests_path: str


@dataclass(frozen=True, slots=True)
class AgentResult:
    """What one agent run produced and what it cost. `branch` is None if nothing was committed.
    `workdir` is the disposable copy the run worked in (set on the host by
    `run_task_in_sandbox`); the hidden-test grader checks `commit_sha` out there."""

    branch: str | None
    commit_sha: str | None
    pr_description: str
    cost_usd: float
    turns: int
    duration_s: float
    stop_reason: str  # "completed" | "max_turns" | "budget" | "timeout" | "error"
    tool_calls: tuple[ToolCall, ...] = ()
    workdir: str | None = None


@dataclass(frozen=True, slots=True)
class ToolCall:
    """One audited tool call, as logged by the hooks. `error` is filled after execution by the
    `PostToolUseFailure` hook (e.g. a Read of a missing file); None when the call succeeded or
    never ran."""

    tool: str
    input: dict[str, object]
    decision: str  # "allow" | "deny"
    reason: str = ""
    tool_use_id: str = ""
    error: str | None = None


@dataclass(frozen=True, slots=True)
class Grade:
    """The hidden-test verdict on one attempt. `broke_other_tests` is True when tests that passed
    before the agent's change fail after it (it feeds `report.classify_failure`)."""

    solved: bool
    broke_other_tests: bool = False


class FailureKind(StrEnum):
    """The failure taxonomy of the report."""

    FILE_NOT_FOUND = "file_not_found"
    BROKE_OTHER_TESTS = "broke_other_tests"
    LOOPED = "looped"
    OVER_BUDGET = "over_budget"
    NO_CHANGE = "no_change"
    OTHER = "other"


@dataclass(frozen=True, slots=True)
class RunRecord:
    """One attempt of one task, graded by the hidden tests."""

    task_id: str
    attempt: int
    solved: bool
    result: AgentResult
    failure: FailureKind | None = None
    notes: list[str] = field(default_factory=list)
