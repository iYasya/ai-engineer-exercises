"""Document loaders: files -> `ExtractedDocument` with per-page text."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

from doc_ingest.models import ExtractedDocument, SourceDocument


class LoaderError(Exception):
    """A file cannot be read or has no usable text (e.g. a scanned PDF without OCR)."""


def discover(root: Path, base_url: str) -> Iterator[SourceDocument]:
    """Yield every `.md`, `.html` and `.pdf` under `root`, sorted by `document_id`.

    `document_id` is the POSIX path relative to `root`; `source_url` is `base_url` + that path;
    `content_hash` is the sha256 of the file bytes. Other extensions and hidden directories
    (`.git`) are ignored.
    """
    raise NotImplementedError


def load_markdown(source: SourceDocument) -> ExtractedDocument:
    """One page with the raw Markdown (front matter stripped, headings and fences kept)."""
    raise NotImplementedError


def load_html(source: SourceDocument) -> ExtractedDocument:
    """One page of text from HTML with headings turned into Markdown `#` lines, and
    scripts, styles and navigation dropped. Tables and code blocks keep their line structure."""
    raise NotImplementedError


def load_pdf(source: SourceDocument) -> ExtractedDocument:
    """One `Page` per PDF page (real page numbers, starting at 1).

    Repeated headers and footers are removed and words hyphenated across line breaks are
    joined. Raises `LoaderError` if no page has text (a scan): the worker marks it failed.
    """
    raise NotImplementedError


def load_document(source: SourceDocument) -> ExtractedDocument:
    """Dispatch on the file extension. Raises `LoaderError` for an unsupported one."""
    raise NotImplementedError
