"""Shared data types. Change them if your design needs it."""

from __future__ import annotations

import enum
from pathlib import Path

from pydantic import BaseModel, Field


class BlockType(enum.StrEnum):
    HEADING = "heading"
    PARAGRAPH = "paragraph"
    LIST_ITEM = "list_item"
    TABLE = "table"


class Block(BaseModel):
    """One structural unit of a document.

    `page` is 1-based; for formats without pages (HTML, DOCX) every block has page 1 unless
    the format exposes page breaks. `level` is set for headings only (1 = top). `rows` is set
    for tables only: a list of rows of cell text, header rows first, merged cells repeated
    in every cell they cover (document your choice if you pick another one).
    """

    type: BlockType
    text: str = ""
    page: int = Field(ge=1)
    level: int | None = None
    rows: list[list[str]] | None = None


class PageRoute(enum.StrEnum):
    FAST = "fast"  # text layer -> fast parser
    OCR = "ocr"  # scan -> OCR
    VISION = "vision"  # hard page -> vision LLM


class RouteDecision(BaseModel):
    """The route chosen for one page and why. One is logged per page."""

    source: str
    page: int = Field(ge=1)
    route: PageRoute
    reason: str  # e.g. "text layer: 1240 chars", "no text layer, 1 full-page image"
    error: str | None = None  # set when the engine raised `PageEngineError`; the page has no blocks


class ConversionStatus(enum.StrEnum):
    OK = "ok"
    CORRUPTED = "corrupted"
    PASSWORD_PROTECTED = "password_protected"
    UNSUPPORTED = "unsupported"


class ConvertedDocument(BaseModel):
    source: str
    blocks: list[Block]
    routes: list[RouteDecision]  # empty for formats without page routing


class ConversionResult(BaseModel):
    """The outcome for one file: a document on success, an explicit status and message otherwise."""

    path: Path
    status: ConversionStatus
    document: ConvertedDocument | None = None
    error: str | None = None


class BatchReport(BaseModel):
    results: list[ConversionResult]

    @property
    def failed(self) -> list[ConversionResult]:
        return [r for r in self.results if r.status is not ConversionStatus.OK]
