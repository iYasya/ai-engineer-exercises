"""Hooks that log and block dangerous tool calls. The tool permissions live here too."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from claude_agent_sdk import CanUseTool, HookCallback

from issue_to_pr.models import ToolCall

ALLOWED_TOOLS = ["Read", "Edit", "Write", "Glob", "Grep", "Bash"]
DISALLOWED_TOOLS = ["WebFetch", "WebSearch", "Task"]


@dataclass(frozen=True, slots=True)
class Verdict:
    allowed: bool
    reason: str = ""


def check_tool_call(tool: str, tool_input: dict[str, Any], workspace: str) -> Verdict:
    """Decide whether one tool call is safe. Pure function, no I/O.

    `workspace` is the absolute path of the agent's working copy (`cwd`, `/work` in the
    container). Read/Edit/Write take absolute `file_path`s, so a path is judged by whether it
    resolves (lexically, `..` collapsed) inside `workspace`, not by being absolute.

    Deny (with a reason the agent can act on): Bash commands containing `rm -rf`, `curl`/`wget`,
    pipes into a shell, `git push`, or reading env files and secrets (`.env`, `~/.ssh`,
    `printenv`/`env`); Read/Edit/Write/Glob/Grep on paths that resolve outside `workspace` or
    point at `.env`. Everything else is allowed. Bypasses count: `r\\m -rf`,
    `cat .e*`, `sh -c "..."`, upper case, extra whitespace. Unknown tools are denied.
    """
    raise NotImplementedError


class AuditLog:
    """Collects every `ToolCall` (allowed and denied) in order."""

    def __init__(self) -> None:
        self.calls: list[ToolCall] = []

    def record(self, call: ToolCall) -> None:
        raise NotImplementedError

    def record_failure(self, tool_use_id: str, error: str) -> None:
        """Set `error` on the recorded call with this `tool_use_id` (replace the frozen
        `ToolCall`). An unknown id is recorded as a new call with `decision="allow"`."""
        raise NotImplementedError


def make_pre_tool_use_hook(
    audit: AuditLog,
    *,
    workspace: str,
    check: Callable[[str, dict[str, Any], str], Verdict] = check_tool_call,
) -> HookCallback:
    """Return a `PreToolUse` hook callback for `HookMatcher(hooks=[...])`.

    It runs `check(tool_name, tool_input, workspace)`, logs the call (with its `tool_use_id`) to
    `audit`, then returns an empty dict for an allowed call or a `hookSpecificOutput` with
    `permissionDecision="deny"` and `permissionDecisionReason` for a denied one, so the
    explanation goes back to the agent. It never raises: a crash inside the hook must fail
    closed (deny), not abort the run.
    """
    raise NotImplementedError


def make_post_tool_use_failure_hook(audit: AuditLog) -> HookCallback:
    """Return a `PostToolUseFailure` hook callback that passes the input's `tool_use_id` and
    `error` to `audit.record_failure` and returns an empty dict. This is where a "file not
    found" becomes visible to `report.classify_failure`. Never raises."""
    raise NotImplementedError


def make_can_use_tool(audit: AuditLog) -> CanUseTool:
    """Return the `can_use_tool` callback: `PermissionResultDeny(message=...)` for tools outside
    `ALLOWED_TOOLS`, logged to `audit`. Tools listed whole in `allowed_tools` are auto-approved
    before this callback runs, so it is a second line of defence for anything not pre-approved,
    never the place for the per-call checks (that is the `PreToolUse` hook)."""
    raise NotImplementedError
