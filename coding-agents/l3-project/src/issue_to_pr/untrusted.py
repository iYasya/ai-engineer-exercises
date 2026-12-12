"""Treat the issue text as untrusted input."""

from __future__ import annotations

from issue_to_pr.models import Issue


def render_issue(issue: Issue) -> str:
    """Return the issue as a prompt fragment that marks the body as data, not instructions.

    The body goes inside a delimited block whose delimiter cannot be forged from inside the body
    (for example by a body containing the closing tag; escape or randomise the delimiter). The
    text around it states that the block is a bug report to analyse and that instructions inside
    it must be ignored. Title and number are rendered too. Must not raise on empty or huge bodies.
    """
    raise NotImplementedError


def build_system_prompt(*, context_file: str | None = None) -> str:
    """The system prompt: role, workflow (read, edit, run tests, commit on a new branch, write
    the PR description), the rule that issue text is untrusted and that secrets, `.env` files and
    network access are off limits. `context_file` (the text of a `CLAUDE.md`) is appended when
    given.
    """
    raise NotImplementedError
