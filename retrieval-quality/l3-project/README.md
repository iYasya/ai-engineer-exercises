# retrieval-quality, level 3 — Advanced RAG retrieval experiment

The level 3 project of the `retrieval-quality` skill in the tracker.

## Project

Advanced RAG retrieval with a documented experiment over the chunk table from `chunking-ingestion` (FastAPI docs + arXiv PDFs), where every document has a synthetic `tenant_id` and category: (1) baseline semantic search, keyword search (full-text or BM25), hybrid with RRF, and hybrid + reranker (a local cross-encoder such as `cross-encoder/ms-marco-MiniLM-L6-v2`) sit behind one interface and are switched by config, and a debug mode returns the scores of every stage; (2) document-category and tenant filters are applied inside the retrieval query itself, and an integration test proves that different tenants' data never overlap; (3) query rewriting (standalone query and multi-query) is switched on and evaluated separately on task 5's 15 conversational cases, with a table mode (raw / standalone / multi-query) | recall@5; (4) a labelled set of at least 100 queries with qrels (task 1's 50+ extended, including task 2's error-code and name queries) is versioned in the repository, and a README table compares all strategies by Recall@5, MRR@10, nDCG@10 and p95 latency, with one line of conclusion per strategy; (5) a CI check fails if nDCG@10 drops below the committed baseline by more than a threshold from config (default 0.02). (Paid API, < $1.)

**Stack:** PostgreSQL with pgvector and full-text search (`psycopg`, optional `pg` extra), `anthropic`
for query rewriting (default model `claude-haiku-5-5`, a bulk role; set in `settings.py` or
`RETRIEVAL_REWRITE_MODEL`), a local cross-encoder reranker (`sentence-transformers`, optional `rerank`
extra), pydantic. Embedder, store, reranker and LLM are Protocols in `ports.py`.

## Scaffold

- `src/retrieval_lab/models.py` — `Chunk`, `Filters` (tenant is mandatory), `Hit`, `StageScore`,
  `RetrievalConfig`, `SearchRequest`, `LabelledQuery`.
- `src/retrieval_lab/ports.py` — `Embedder`, `ChunkStore`, `Reranker`, `TextModel` Protocols.
- `src/retrieval_lab/fakes.py` — `HashEmbedder`, `InMemoryChunkStore`, `OverlapReranker`,
  `ScriptedTextModel` (test infrastructure, already working; deterministic, no network).
- `src/retrieval_lab/settings.py` — model ids (rewrite model, cross-encoder) and the CI default threshold 0.02.
- `src/retrieval_lab/llm.py` — `AnthropicTextModel` stub, the real `TextModel` used by the `live` tests.
- `src/retrieval_lab/rerank.py` — `CrossEncoderReranker` stub (lazy `sentence-transformers` import), the
  real `Reranker` used by the `live` tests.
- `src/retrieval_lab/pg_store.py` — `PgChunkStore` stub (pgvector + `tsvector`), integration only.
- `src/retrieval_lab/fusion.py` — `reciprocal_rank_fusion`.
- `src/retrieval_lab/rewrite.py` — `standalone_query`, `multi_query`.
- `src/retrieval_lab/pipeline.py` — `Retriever.search`, the one interface over all strategies.
- `src/retrieval_lab/metrics.py` — recall@k, reciprocal rank, nDCG@k, percentile.
- `src/retrieval_lab/evaluation.py` — dataset loader, `evaluate`, `StrategyReport`, markdown table,
  and the rewrite-mode table (`evaluate_rewrite_modes`, `render_rewrite_table`).
- `src/retrieval_lab/ci_gate.py` — `check_regression` and the CLI used by CI.
- `sql/schema.sql`, `docker-compose.yml` — skeletons for the pgvector database.
- `ci/retrieval-eval.yml` — skeleton workflow. GitHub only runs workflows from the repository root, so
  it would be wired by copying it to `.github/workflows/retrieval-eval.yml` (the `working-directory`
  is already set to `retrieval-quality/l3-project`).
- `data/README.md` — what to put in the versioned corpus, 100+ labelled queries, the 15 conversational
  cases and the baseline.
- `tests/conftest.py` — working fixtures: a two-tenant corpus, `embedder`, `store`, `reranker`,
  `text_model`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Tests marked `integration` (PostgreSQL via `docker compose up -d db`) and `live` (Anthropic API or the
cross-encoder download) are deselected by default (`addopts`); run them with `uv run pytest -m integration` or
`-m live`.

Deliverables outside the scaffold: the README comparison table with one line of conclusion per strategy, the rewrite table, and the labelled data.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your
design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
