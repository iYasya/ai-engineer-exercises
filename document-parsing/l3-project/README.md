# document-parsing, level 3 — Document-to-Markdown Converter

The level 3 project of the `document-parsing` skill in the tracker.

## Project

A document-to-structured-Markdown service for RAG ingestion: (1) it accepts PDFs (digital and scanned), DOCX and HTML and returns Markdown and JSON with headings, tables and the page number of every block; (2) it routes pages by rules on the page profile (text characters, image coverage, table and column signals): pages with a text layer go to PyMuPDF, scans to Tesseract OCR, hard pages (tables, multi-column, forms) to a vision LLM, and the chosen route and the signal that decided it are logged per page; (3) an eval set of 30+ pages with ground truth, taken from the L2 tasks (arXiv papers, Internet Archive scans, the financial-report tables from Task 3), reports a table (route, pages, CER, table cell accuracy, reading-order errors), and CI fails when a metric misses the thresholds in the config; (4) a corrupted or password-protected file gets an explicit error status and does not stop the batch. (Paid API, ~$0.5 per full eval run.)

**Stack:** PyMuPDF (fast parser and page profiling), `python-docx`, `beautifulsoup4`, Tesseract via
`pytesseract` and Docling in the optional `heavy` extra, `anthropic` SDK for the vision route
(a bulk role: the model id comes from `config.py`, default `claude-haiku-5-5`, overridable with
`DOC_CONVERT_VISION_MODEL`; send no `temperature`, set `effort`), pydantic.

## Scaffold

- `src/doc_convert/config.py` — `VisionSettings` (model, effort, max tokens) and `vision_settings_from_env`.
- `src/doc_convert/models.py` — `Block`, `PageRoute`, `RouteDecision`, `ConversionStatus`,
  `ConvertedDocument`, `ConversionResult`, `BatchReport`.
- `src/doc_convert/engines.py` — `FastParser`, `OcrEngine`, `VisionParser` protocols, `PageEngineError`, and the stubs
  `PyMuPdfFastParser`, `TesseractOcr`, `AnthropicVisionParser` (takes `VisionSettings`).
- `src/doc_convert/router.py` — `PageProfile` (chars, image coverage, tables, columns, forms), `RoutingConfig`, `profile_page`, `choose_route`, `log_route`.
- `src/doc_convert/formats.py` — DOCX and HTML converters.
- `src/doc_convert/pdf.py` — `convert_pdf`, `PdfEngines`, the two error types.
- `src/doc_convert/render.py` — `to_markdown`, `to_json`.
- `src/doc_convert/service.py` — `convert_file`, `convert_batch` with explicit error statuses.
- `src/doc_convert/metrics.py` — `cer`, `table_cell_accuracy`, `reading_order_errors`.
- `src/doc_convert/evaluation.py` — eval-set loader, `run_eval` (metrics per route), `EvalReport.to_table`, thresholds read from
  the config, CI entry point `main`.
- `src/doc_convert/fakes.py` — `FakeFastParser`, `FakeOcr`, `FakeVision`: deterministic canned engines
  with `failing` (page error) and `buggy` (bug) hooks (test infrastructure, already working).
- `tests/conftest.py` — working fixtures that generate sample PDFs (digital, scanned, mixed,
  password-protected, truncated) with PyMuPDF, and the fake `engines`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.
- `ci/eval.yml` — a CI job skeleton; the real eval calls a paid vision API, so it runs on
  `workflow_dispatch` and a schedule, not on every push. GitHub only runs workflows from the repository
  root, so to wire it up copy it to `.github/workflows/` and set `working-directory`.
- `eval/` — place for the 30+ page eval set, its `manifest.json` and the thresholds config
  `eval/thresholds.toml` (keys `max_cer`, `min_table_accuracy`, `max_reading_order_errors`), all
  data you collect, label and write (the folder's README lists which L2 tasks the pages come from).
  CI passes the config to the eval: `python -m doc_convert.evaluation --manifest eval/manifest.json
  --thresholds eval/thresholds.toml`.

Markers deselected by default (`addopts`): `heavy` (needs `uv sync --extra heavy` and the Tesseract
binary), `integration` (the real eval set on disk), `live` (the real Anthropic API). Run them with
`uv run pytest -m heavy` and so on. The `heavy` extra (Docling, pytesseract) is not needed for
the default checks; the lock includes it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
