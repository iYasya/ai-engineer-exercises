# structured-output, level 3 — AI Document Extractor

The level 3 project of the `structured-output` skill in the tracker.

## Project

AI Document Extractor: an HTTP service takes document text and uses Structured Outputs to return data
under a Pydantic schema: title, date, organisation, amounts, counterparties and document type. Missing
or uncertain fields come back as `null` with an uncertainty flag instead of being invented; invalid
documents produce a controlled error, not a 500; there is a streaming endpoint; token usage and cost of
every request are stored; 50 test documents are processed without schema violations; and unit tests
with a mocked model cover the schema, validators and error handling.

**Stack:** `anthropic` (`messages.parse` with `output_format=DocumentDraft`, `messages.stream`), FastAPI,
pydantic. Default model `claude-opus-5-5`: $4 input / $20 output per 1M tokens.

## Scaffold

- `src/document_extractor/schema.py` — `DocumentDraft` (the model's output format), `DocumentData`
  (adds `check_total`), `Extracted[T]` (value + uncertainty flag).
- `src/document_extractor/extractor.py` — `Extractor.extract` (with repair) and `Extractor.stream`.
- `src/document_extractor/pricing.py` — the price table and `cost`.
- `src/document_extractor/store.py` — `RequestRecord` and the `UsageStore` protocol (pick a backend).
- `src/document_extractor/api.py` — `create_app`: `/extract` and `/extract/stream`.
- `src/document_extractor/evaluate.py` — the `extractor-eval` command.
- `eval/documents/` — put the 50 test documents here.
- `tests/conftest.py` — `mock_client`, an autospecced `AsyncAnthropic` with `messages.parse` as an `AsyncMock`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped, `uv run extractor-eval` reports 0 schema violations on 50 documents, and
all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
ANTHROPIC_API_KEY=… uv run extractor-eval
```
