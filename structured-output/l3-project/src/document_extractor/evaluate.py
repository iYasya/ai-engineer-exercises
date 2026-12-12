"""Run the extractor over `eval/documents/*.txt`. Implement `main`."""

from __future__ import annotations

from collections.abc import Sequence


def main(argv: Sequence[str] | None = None) -> int:
    """`extractor-eval [--dir eval/documents]`: extract every document and print
    the number processed, schema violations (count and rate), repairs used,
    total cost and the average cost per document.

    On documents tagged as missing a date or an organisation (see `eval/documents/README.md`)
    also print the count of invented values: a non-null date or organisation where the document
    has none. Exit code 1 if any violation or any invented value."""
    raise NotImplementedError
