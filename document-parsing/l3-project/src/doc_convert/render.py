"""Serialisation of a converted document."""

from __future__ import annotations

from doc_convert.models import ConvertedDocument


def to_markdown(document: ConvertedDocument) -> str:
    """Markdown: `#` headings by level, `-` list items, GFM pipe tables (the first row is the
    header; escape `|` and newlines in cells). Blocks keep document order.

    Edge cases: an empty document gives an empty string; a table without rows is skipped.
    """
    raise NotImplementedError


def to_json(document: ConvertedDocument) -> str:
    """JSON with every block's type, text or rows, level and page number, plus the page routes.
    Must round-trip through `ConvertedDocument.model_validate_json`."""
    raise NotImplementedError
