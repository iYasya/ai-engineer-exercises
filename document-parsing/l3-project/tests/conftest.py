"""Fixtures. The sample files are generated with PyMuPDF/python-docx into `tmp_path`, so no binary
fixtures are committed. Engines are the fakes from `doc_convert.fakes`: tests never run real OCR,
Docling or a model."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pymupdf
import pytest

from doc_convert.fakes import FakeFastParser, FakeOcr, FakeVision
from doc_convert.pdf import PdfEngines
from doc_convert.router import RoutingConfig

PdfBuilder = Callable[[Path], Path]

LOREM = "Quarterly revenue grew by twelve percent. " * 5


@pytest.fixture
def engines() -> PdfEngines:
    return PdfEngines(
        fast=FakeFastParser(),
        ocr=FakeOcr(),
        vision=FakeVision(),
        routing=RoutingConfig(),
    )


@pytest.fixture
def digital_pdf(tmp_path: Path) -> Path:
    """Two pages with a real text layer."""
    doc = pymupdf.open()
    for _ in range(2):
        doc.new_page().insert_text((72, 72), LOREM)
    path = tmp_path / "digital.pdf"
    doc.save(str(path))
    return path


@pytest.fixture
def scanned_pdf(tmp_path: Path) -> Path:
    """One page that is only a full-page image: no text layer."""
    pix = pymupdf.Pixmap(pymupdf.csGRAY, pymupdf.IRect(0, 0, 200, 280), False)
    pix.clear_with(200)
    doc = pymupdf.open()
    page = doc.new_page(width=200, height=280)
    page.insert_image(page.rect, pixmap=pix)
    path = tmp_path / "scan.pdf"
    doc.save(str(path))
    return path


@pytest.fixture
def mixed_pdf(tmp_path: Path, digital_pdf: Path, scanned_pdf: Path) -> Path:
    """Page 1 digital, page 2 scanned."""
    doc = pymupdf.open(str(digital_pdf))
    doc.insert_pdf(pymupdf.open(str(scanned_pdf)))
    doc.delete_page(1)
    path = tmp_path / "mixed.pdf"
    doc.save(str(path))
    return path


@pytest.fixture
def password_pdf(tmp_path: Path) -> Path:
    doc = pymupdf.open()
    doc.new_page().insert_text((72, 72), "secret")
    path = tmp_path / "locked.pdf"
    doc.save(
        str(path),
        encryption=pymupdf.PDF_ENCRYPT_AES_256,
        user_pw="user-pw",
        owner_pw="owner-pw",
    )
    return path


@pytest.fixture
def corrupted_pdf(tmp_path: Path, digital_pdf: Path) -> Path:
    path = tmp_path / "broken.pdf"
    path.write_bytes(digital_pdf.read_bytes()[:80])
    return path
