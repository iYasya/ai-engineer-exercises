# document-parsing, level 3 — Document-to-Markdown Converter

The level 3 project of the `document-parsing` skill in the tracker.

## Project

A document-to-structured-Markdown service for RAG ingestion: (1) it accepts PDFs (digital and
scanned), DOCX and HTML and returns Markdown and JSON with headings, tables and the page number of
every block; (2) it routes pages: pages with a text layer go to a fast parser, scans to OCR, hard
pages to a vision LLM, and the chosen route is logged per page; (3) an eval set of 30+ pages with
ground truth reports CER, table accuracy and reading-order errors and runs in CI; (4) a corrupted or
password-protected file gets an explicit error status and does not stop the batch.

**Stack:** PyMuPDF (fast parser and page profiling), `python-docx`, `beautifulsoup4`, Tesseract via
`pytesseract` and Docling in the optional `heavy` extra, `anthropic` SDK for the vision route
(default model `claude-opus-5-5`), pydantic.

## Scaffold

- `src/doc_convert/models.py` — `Block`, `PageRoute`, `RouteDecision`, `ConversionStatus`,
  `ConvertedDocument`, `ConversionResult`, `BatchReport`.
- `src/doc_convert/engines.py` — `FastParser`, `OcrEngine`, `VisionParser` protocols, `PageEngineError`, and the stubs
  `PyMuPdfFastParser`, `TesseractOcr`, `AnthropicVisionParser`.
- `src/doc_convert/router.py` — `PageProfile`, `RoutingConfig`, `profile_page`, `choose_route`, `log_route`.
- `src/doc_convert/formats.py` — DOCX and HTML converters.
- `src/doc_convert/pdf.py` — `convert_pdf`, `PdfEngines`, the two error types.
- `src/doc_convert/render.py` — `to_markdown`, `to_json`.
- `src/doc_convert/service.py` — `convert_file`, `convert_batch` with explicit error statuses.
- `src/doc_convert/metrics.py` — `cer`, `table_cell_accuracy`, `reading_order_errors`.
- `src/doc_convert/evaluation.py` — eval-set loader, `run_eval`, thresholds, CI entry point `main`.
- `src/doc_convert/fakes.py` — `FakeFastParser`, `FakeOcr`, `FakeVision`: deterministic canned engines
  with `failing` (page error) and `buggy` (bug) hooks (test infrastructure, already working).
- `tests/conftest.py` — working fixtures that generate sample PDFs (digital, scanned, mixed,
  password-protected, truncated) with PyMuPDF, and the fake `engines`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.
- `ci/eval.yml` — a CI job skeleton. GitHub only runs workflows from the repository root, so to wire
  it up copy it to `.github/workflows/` and set `working-directory`.
- `eval/` — place for the 30+ page eval set and its `manifest.json` (data you collect and label).

Markers deselected by default (`addopts`): `heavy` (needs `uv sync --extra heavy` and the Tesseract
binary), `integration` (the real eval set on disk), `live` (the real Anthropic API). Run them with
`uv run pytest -m heavy` and so on. The `heavy` extra (Docling, pytesseract) is not needed for
the default checks; the lock includes it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Deliverables outside the scaffold: the comparison write-up of the parsers on the eval set.

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
