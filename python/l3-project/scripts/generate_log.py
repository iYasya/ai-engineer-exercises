"""Log generator for the analyzer: reuse your Task 5 script or implement this stub."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path


def generate(path: Path, size_mb: int, malformed_share: float = 0.01, seed: int = 0) -> int:
    """Write a log of at least `size_mb` MB to `path` and return the number of lines written.

    Line format: `<ISO-8601 timestamp> <LEVEL> <source>: <message>`, for example
    `2026-12-09T10:00:01+00:00 ERROR db: connection lost`. About `malformed_share` of the lines
    (0.0-1.0) are broken on purpose (no level, bad timestamp, empty line). The same `seed` gives
    the same file. Write line by line: the generator must not hold the file in memory.
    """
    raise NotImplementedError


def main(argv: Sequence[str] | None = None) -> int:
    """`python scripts/generate_log.py PATH --size-mb 100 [--malformed-share 0.01] [--seed 0]`."""
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
