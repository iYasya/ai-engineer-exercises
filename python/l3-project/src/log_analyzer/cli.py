"""The `log-analyzer` command (entry point in pyproject.toml). Implement `main`."""

from __future__ import annotations

from collections.abc import Sequence


def main(argv: Sequence[str] | None = None) -> int:
    """`log-analyzer PATH [--format json|csv] [--top N] [--output FILE]`.

    Writes to stdout unless `--output` is given. Returns the exit code:
    0 on success, 2 on bad arguments, 1 when the file cannot be read (message on stderr).
    """
    raise NotImplementedError
