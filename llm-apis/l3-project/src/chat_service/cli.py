"""The `chat` command (entry point in pyproject.toml). Implement `main`."""

from __future__ import annotations

from collections.abc import Sequence


def main(argv: Sequence[str] | None = None) -> int:
    """`chat [--conversation ID]`: an interactive loop on stdin/stdout.

    Prints the conversation id on start, so it can be resumed later; prints
    `[truncated]` after a reply cut by the token limit; exits on EOF or `/quit`.
    Builds `Settings`, the provider and the store; runs the async loop with `asyncio.run`.
    """
    raise NotImplementedError
