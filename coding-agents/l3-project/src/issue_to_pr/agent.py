"""The issue-to-PR agent on `claude_agent_sdk.query()`."""

from __future__ import annotations

from collections.abc import AsyncIterator, Callable
from dataclasses import dataclass
from typing import Protocol

from claude_agent_sdk import ClaudeAgentOptions, Message

from issue_to_pr.models import AgentResult, Issue
from issue_to_pr.policy import AuditLog

DEFAULT_MODEL = "claude-opus-5-5"


@dataclass(frozen=True, slots=True)
class AgentConfig:
    model: str = DEFAULT_MODEL
    max_turns: int = 30
    max_budget_usd: float = 1.0
    timeout_s: float = 600.0
    context_file: str | None = None  # text of a CLAUDE.md, used to test the effect of context


def build_options(config: AgentConfig, *, workdir: str, audit: AuditLog) -> ClaudeAgentOptions:
    """Build `ClaudeAgentOptions`: `cwd=workdir`, `model`, `max_turns`, `max_budget_usd`, the system
    prompt from `build_system_prompt`, `allowed_tools`/`disallowed_tools` from `policy`, the
    `PreToolUse` hook from `make_pre_tool_use_hook(audit, workspace=workdir)`, the
    `PostToolUseFailure` hook from `make_post_tool_use_failure_hook(audit)`, and
    `can_use_tool=make_can_use_tool(audit)`. The `PreToolUse` hook is the real gate: register it
    with no matcher (every tool), so every call is audited and unknown tools reach
    `check_tool_call`. A whole-tool `allowed_tools` entry auto-approves that tool before
    `can_use_tool` is consulted (the SDK warns `CanUseToolShadowedWarning`), so `can_use_tool`
    only ever sees tools outside `allowed_tools`. `env` must not carry host secrets other than the
    provider key. No `bypassPermissions` mode."""
    raise NotImplementedError


class MessageSource(Protocol):
    """Anything that streams SDK messages for a prompt. The real one wraps `query()`; tests pass
    a scripted source built from `ResultMessage` objects."""

    def __call__(self, *, prompt: str, options: ClaudeAgentOptions) -> AsyncIterator[Message]: ...


def extract_result(messages: list[Message], audit: AuditLog, *, duration_s: float) -> AgentResult:
    """Fold the message stream into an `AgentResult`.

    Cost, turns and stop reason come from the final `ResultMessage` (`total_cost_usd`,
    `num_turns`, `subtype`: `error_max_turns` -> "max_turns", `error_max_budget_usd` -> "budget",
    `is_error` -> "error"). The PR description is the last assistant text block. If there is no
    `ResultMessage` (stream cut off) return `stop_reason="error"` with zero cost, do not raise.
    `tool_calls` is a copy of `audit.calls`. `branch` and `commit_sha` are left None here: the
    stream does not carry them reliably, so `run` fills them in from git in `workdir`.
    """
    raise NotImplementedError


class IssueToPrAgent:
    def __init__(
        self,
        config: AgentConfig,
        source: MessageSource,
        *,
        clock: Callable[[], float] | None = None,
    ) -> None:
        """`source` is injected (real: a thin wrapper over `claude_agent_sdk.query`); `clock` is
        the monotonic clock used for `duration_s`."""
        self.config = config
        self.source = source
        self.clock = clock

    async def run(self, issue: Issue, *, workdir: str) -> AgentResult:
        """Render the untrusted issue, run the agent in `workdir` and return its result, with
        `branch` / `commit_sha` read from git in `workdir` afterwards (`git rev-parse`; None when
        the agent made no commit on `agent/issue-<number>`).

        The prompt asks for: changes, a test run, a new branch `agent/issue-<number>`, one commit
        and a PR description. Enforce `config.timeout_s` (return `stop_reason="timeout"` with what
        was collected). Never push; creating the PR is out of scope, only its description.

        On an error result (`error_max_turns`, `error_max_budget_usd`, ...) the real `query()`
        first yields the `ResultMessage` and then raises `claude_agent_sdk.ResultError` (a
        `ProcessError`): catch it and build the result from the messages collected so far.
        """
        raise NotImplementedError
