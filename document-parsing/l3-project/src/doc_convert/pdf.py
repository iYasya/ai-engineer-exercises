"""PDF conversion: open, route every page, run the chosen engine."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from doc_convert.engines import FastParser, OcrEngine, VisionParser
from doc_convert.models import ConvertedDocument
from doc_convert.router import RoutingConfig


class PasswordProtectedError(Exception):
    """The PDF needs a password and none (or a wrong one) was supplied."""


class CorruptedDocumentError(Exception):
    """The file cannot be opened or parsed as the format its extension claims."""


@dataclass(slots=True)
class PdfEngines:
    fast: FastParser
    ocr: OcrEngine
    vision: VisionParser
    routing: RoutingConfig


async def convert_pdf(path: Path, engines: PdfEngines) -> ConvertedDocument:
    """Convert every page of a PDF through its chosen route.

    Each block carries its 1-based page number and each page gets one logged `RouteDecision`
    (also returned in `ConvertedDocument.routes`). One failing page engine must not lose the
    pages that worked: a `PageEngineError` is recorded in that page's `RouteDecision.error` and
    the page contributes no blocks; any other engine exception propagates (it is a bug).

    Raises `PasswordProtectedError` or `CorruptedDocumentError`; never returns partial data
    for an unopenable file.
    """
    raise NotImplementedError
