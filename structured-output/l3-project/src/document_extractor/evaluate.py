"""Run the extractor over `eval/documents/*.txt`. Implement `main`."""

from __future__ import annotations

from collections.abc import Sequence


def main(argv: Sequence[str] | None = None) -> int:
    """`extractor-eval [--dir eval/documents]`: extract every document and print
    the number processed, schema violations (count and rate), repairs used,
    total and average cost per document. Exit code 1 if any violation."""
    raise NotImplementedError
