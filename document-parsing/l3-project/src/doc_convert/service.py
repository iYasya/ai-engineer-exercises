"""Entry points: one file and a batch."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from doc_convert.models import BatchReport, ConversionResult
from doc_convert.pdf import PdfEngines


async def convert_file(path: Path, engines: PdfEngines) -> ConversionResult:
    """Dispatch by extension (`.pdf`, `.docx`, `.html`/`.htm`) and convert.

    Never raises for a bad input file: a corrupted file gives status `CORRUPTED`, a
    password-protected one `PASSWORD_PROTECTED`, an unknown extension `UNSUPPORTED`, each with an
    explicit `error` message. Programming errors (bugs) still propagate.
    """
    raise NotImplementedError


async def convert_batch(paths: Sequence[Path], engines: PdfEngines) -> BatchReport:
    """Convert files one after another (or with a concurrency limit); one failing file must not
    stop the others. `results` keep the order of `paths`."""
    raise NotImplementedError
