"""The `log-analyzer` command (entry point in pyproject.toml)."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from log_analyzer.formatters import FORMATTERS
from log_analyzer.parser import read_records
from log_analyzer.stats import collect


def main(argv: Sequence[str] | None = None) -> int:
    """`log-analyzer PATH [--format json|csv] [--top N] [--output FILE]`.

    Writes to stdout unless `--output` is given. Returns the exit code:
    0 on success, 2 on bad arguments, 1 when the file cannot be read (message on stderr).
    """
    parser = argparse.ArgumentParser(prog="log-analyzer")
    parser.add_argument("PATH", type=Path)
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--format", default="json", choices=sorted(FORMATTERS))
    parser.add_argument("--output", type=Path, default=None)

    args = parser.parse_args(argv)

    try:
        records = read_records(args.PATH)
        stats = collect(records=records, top=args.top)
    except OSError as err:
        print(f"log-analyzer: cannot read {args.PATH}: {err}", file=sys.stderr)
        return 1

    formatter = FORMATTERS[args.format]

    if args.output is None:
        formatter.write(stats, sys.stdout)
    else:
        with args.output.open("w", encoding="utf-8") as out:
            formatter.write(stats, out)
    return 0
