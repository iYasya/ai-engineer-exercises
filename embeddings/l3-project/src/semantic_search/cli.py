"""CLI: `semantic-search index|query|report` (argparse)."""

from __future__ import annotations

from collections.abc import Sequence


def main(argv: Sequence[str] | None = None) -> int:
    """Subcommands:

    - `index --docs docs.jsonl --dir .index --model <name>`: build or update the index and print
      the `BuildReport`.
    - `query "text" --dir .index --mode semantic|keyword -k 5`: print ranked hits. A model that
      differs from the index exits with code 2 and a message naming both models.
    - `report --docs ... --queries queries.jsonl`: print the markdown comparison report.

    Returns the process exit code.
    """
    raise NotImplementedError
