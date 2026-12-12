"""Parser back ends behind Protocols, so tests use deterministic fakes (see `fakes.py`)
and the real ones (PyMuPDF, Tesseract, a vision LLM) stay swappable."""

from __future__ import annotations

from typing import Protocol

from anthropic import AsyncAnthropic

from doc_convert.config import VisionSettings
from doc_convert.models import Block


class PageEngineError(Exception):
    """An engine could not convert one page (unreadable image, OCR failure, a vision reply that
    breaks the schema). `convert_pdf` records it on that page's route and goes on; any other
    exception from an engine is a bug and propagates."""


class FastParser(Protocol):
    """Parses one page that has a text layer."""

    def parse_page(self, pdf_path: str, page_number: int) -> list[Block]:
        """Blocks of the 1-based page in reading order, with headings and tables detected. Raises
        `PageEngineError` when the page cannot be converted."""
        ...


class OcrEngine(Protocol):
    """Recognises one scanned page."""

    def recognize_page(self, pdf_path: str, page_number: int) -> list[Block]:
        """Blocks recognised from the rendered page image. Raises
        `PageEngineError` when the page cannot be converted."""
        ...


class VisionParser(Protocol):
    """Parses one hard page (forms, charts, handwriting) with a vision model."""

    async def parse_page(self, pdf_path: str, page_number: int) -> list[Block]:
        """Blocks from the model's Markdown/JSON answer; raises `PageEngineError` if the answer
        does not follow the schema."""
        ...


class PyMuPdfFastParser:
    """`FastParser` on PyMuPDF `page.get_text("dict")` and `page.find_tables()`."""

    def parse_page(self, pdf_path: str, page_number: int) -> list[Block]:
        raise NotImplementedError


class TesseractOcr:
    """`OcrEngine` on Tesseract (extra `heavy`; import `pytesseract` lazily). Render the page at
    the DPI and `--psm` you found best in the level 2 OCR task; make both constructor arguments."""

    def __init__(self, dpi: int = 300, psm: int = 3) -> None:
        self.dpi = dpi
        self.psm = psm

    def recognize_page(self, pdf_path: str, page_number: int) -> list[Block]:
        raise NotImplementedError


class AnthropicVisionParser:
    """`VisionParser` that sends the rendered page image to Claude and asks for Markdown that
    follows a given schema. Records nothing itself: the caller measures cost and latency.

    The model comes from `VisionSettings` (default `claude-haiku-5-5`, a bulk role); send no
    `temperature`, set `output_config.effort` from the settings and ask for the schema with
    `output_config.format` (or `messages.parse`)."""

    def __init__(self, client: AsyncAnthropic, settings: VisionSettings) -> None:
        self.client = client
        self.settings = settings

    async def parse_page(self, pdf_path: str, page_number: int) -> list[Block]:
        raise NotImplementedError
