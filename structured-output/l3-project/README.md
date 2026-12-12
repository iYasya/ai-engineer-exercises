# structured-output, level 3 — AI Document Extractor

The level 3 project of the `structured-output` skill in the tracker.

## Project

AI Document Extractor, an HTTP service over the 50 test documents from Task 8 (invoices, contracts, acts): (1) it takes document text and uses Structured Outputs to return data under a Pydantic schema (title, date, organisation, amounts, counterparties and a `Literal` document type) with a business validator (line items sum to the total) and repair of at most 2 attempts; (2) missing or uncertain fields come back as `null` with an uncertainty flag instead of being invented, checked on the documents that lack a date or organisation; (3) invalid input gets a 422 and a failed extraction a 502, never a 500; (4) a streaming endpoint sends partial JSON and validates and stores only the completed object; (5) token usage and cost of every request, including failures, are stored, and an eval command on the 50 documents prints 0 schema violations and the average cost per document; unit tests with a mocked model cover the schema, validators and error handling. (Paid API, ~$2.)

**Stack:** `anthropic` (`messages.parse` with `output_format=DocumentDraft`, `messages.stream`), FastAPI,
pydantic. Default model `claude-opus-5-5` ($4 input / $20 output per 1M tokens), the main answer role where
quality matters; the id lives in `config.py` (or `EXTRACTOR_MODEL`), not in calls. Opus 5.5 thinks
always, thinking counts toward `max_tokens` (default 16000) and `effort` is set explicitly; no
`temperature`.

## Scaffold

- `src/document_extractor/config.py` — model id, `max_tokens` and effort constants.
- `src/document_extractor/schema.py` — `DocumentDraft` (the model's output format), `DocumentData`
  (adds `check_total`), `Extracted[T]` (value + uncertainty flag).
- `src/document_extractor/extractor.py` — `Extractor.extract` (with repair) and `Extractor.stream`.
- `src/document_extractor/pricing.py` — the price table and `cost`.
- `src/document_extractor/store.py` — `RequestRecord` and the `UsageStore` protocol (pick a backend).
- `src/document_extractor/api.py` — `create_app`: `/extract` and `/extract/stream`.
- `src/document_extractor/evaluate.py` — the `extractor-eval` command: violations, repairs, total and
  average cost per document, and invented values on documents tagged as missing a date or organisation.
- `eval/documents/` — the 50 test documents from Task 8 go here; see its README for the tag names.
- `tests/conftest.py` — `mock_client`, an autospecced `AsyncAnthropic` with `messages.parse` as an `AsyncMock`.
- `tests/test_*.py` — a test plan (schema, validators, extractor, API, eval command): every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped, `uv run extractor-eval` reports 0 schema violations and the average cost per document on the 50 documents, and
all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
ANTHROPIC_API_KEY=… uv run extractor-eval
```
