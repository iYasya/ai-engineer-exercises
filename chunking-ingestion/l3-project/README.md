# chunking-ingestion, level 3 — Incremental Document Ingestion Pipeline

The level 3 project of the `chunking-ingestion` skill in the tracker.

## Project

An ingestion pipeline from a folder or Git repository of documents (Markdown, HTML, PDF) into
PostgreSQL with pgvector: (1) structure-aware chunking with configurable size and overlap, each chunk
carrying source and position metadata; (2) incremental sync by content hash: unchanged documents are
not re-embedded and deleted ones are removed, proven by a test; (3) processing in a worker with
retries, where a failing document gets an error status and does not stop the whole run; (4) a report
compares at least two chunking strategies on an eval set of 30+ questions by hit rate@5.

**Stack:** `pypdf` and `beautifulsoup4` loaders, PostgreSQL + pgvector via `psycopg` 3, pydantic.
A real embedding provider (Voyage, OpenAI or a local model) goes behind the `Embedder` protocol;
add its SDK when you pick one (Anthropic has no embeddings endpoint).

## Scaffold

- `src/doc_ingest/models.py` — `SourceDocument`, `ExtractedDocument`, `Chunk`, `ChunkMetadata`, statuses, `IngestReport`.
- `src/doc_ingest/loaders.py` — `discover` and the Markdown / HTML / PDF loaders.
- `src/doc_ingest/chunking.py` — `ChunkingConfig`, `FixedSizeChunker` (baseline), `StructureAwareChunker`;
  `WhitespaceTokenCounter` is working test infrastructure.
- `src/doc_ingest/embeddings.py` — `Embedder` protocol; `HashEmbedder` is working test infrastructure
  (deterministic fake vectors, call counter, `fail_next`).
- `src/doc_ingest/store.py` — `VectorStore` protocol, `InMemoryStore` (fake for unit tests, to implement
  first) and `PgVectorStore`.
- `src/doc_ingest/sync.py` — `content_hash`, `chunk_id`, `plan_sync`.
- `src/doc_ingest/worker.py` — `IngestWorker` with retries, failure isolation and re-indexing.
- `src/doc_ingest/evaluation.py` — eval-set loader, `hit_rate_at_k`, `compare_strategies` report.
- `db/schema.sql` — a TODO skeleton of the pgvector schema.
- `tests/fixtures/docs/` — two tiny sample documents (Markdown with a code fence and a table, HTML).
  PDF fixtures are not shipped: generate one in tests or add your own.
- `tests/conftest.py` — `docs_dir` (writable copy of the fixtures), `embedder`, `store`, `counter`, `config`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Deliverables outside the scaffold: the 30+ question eval set (JSONL) over your own corpus and the written
comparison report.

## Markers

`integration` (needs PostgreSQL with pgvector, DSN in `DOC_INGEST_DSN`; run your own instance) and `live`
(real embedding API, needs your provider's key) are deselected by default via `addopts`. Run them with
`uv run pytest -m integration -o addopts=""` (or `-m live`). Everything else runs offline with the fakes.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
