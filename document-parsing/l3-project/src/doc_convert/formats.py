"""Converters for formats without per-page routing: DOCX and HTML."""

from __future__ import annotations

from pathlib import Path

from doc_convert.models import Block


def convert_docx(path: Path) -> list[Block]:
    """Headings (from Word heading styles), paragraphs, list items and tables of a DOCX file,
    in document order.

    Raises `CorruptedDocumentError` if the file is not a valid DOCX (corrupted or wrong format),
    so `convert_file` can tell bad input from a bug.
    """
    raise NotImplementedError


def convert_html(html: str, source: str = "") -> list[Block]:
    """Main content of an HTML page as blocks: `h1`-`h6` become headings with `level`, `li` list
    items, `table` tables with rows. Navigation, scripts and footers are dropped.
    """
    raise NotImplementedError
