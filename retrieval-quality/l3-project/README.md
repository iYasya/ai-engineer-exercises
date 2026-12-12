# retrieval-quality, level 3 — Advanced RAG retrieval experiment

The level 3 project of the `retrieval-quality` skill in the tracker.

## Project

Advanced RAG retrieval with a documented experiment: (1) baseline semantic search, keyword search
(full-text or BM25), hybrid with RRF, and hybrid + reranker sit behind one interface and are switched
by config, and a debug mode returns the scores of every stage; (2) document-category and tenant filters
are applied inside the retrieval query itself, and an integration test proves that different tenants'
data never overlap; (3) query rewriting (standalone query and multi-query) is switched on and
evaluated separately; (4) a labelled set of at least 100 queries with qrels is versioned in the
repository, and a report compares all strategies by Recall@5, MRR@10, nDCG@10 and p95 latency and
draws conclusions; (5) a CI check fails if nDCG@10 drops below the baseline by more than a set
threshold.

**Stack:** PostgreSQL with pgvector and full-text search (`psycopg`, optional `pg` extra), `anthropic`
for query rewriting (default model `claude-opus-5-5`), pydantic. Embedder, store, reranker and LLM are
Protocols in `ports.py`.

## Scaffold

- `src/retrieval_lab/models.py` — `Chunk`, `Filters` (tenant is mandatory), `Hit`, `StageScore`,
  `RetrievalConfig`, `SearchRequest`, `LabelledQuery`.
- `src/retrieval_lab/ports.py` — `Embedder`, `ChunkStore`, `Reranker`, `TextModel` Protocols.
- `src/retrieval_lab/fakes.py` — `HashEmbedder`, `InMemoryChunkStore`, `OverlapReranker`,
  `ScriptedTextModel` (test infrastructure, already working; deterministic, no network).
- `src/retrieval_lab/llm.py` — `AnthropicTextModel` and `LlmReranker` stubs, the real `TextModel` and
  `Reranker` used by the `live` tests.
- `src/retrieval_lab/pg_store.py` — `PgChunkStore` stub (pgvector + `tsvector`), integration only.
- `src/retrieval_lab/fusion.py` — `reciprocal_rank_fusion`.
- `src/retrieval_lab/rewrite.py` — `standalone_query`, `multi_query`.
- `src/retrieval_lab/pipeline.py` — `Retriever.search`, the one interface over all strategies.
- `src/retrieval_lab/metrics.py` — recall@k, reciprocal rank, nDCG@k, percentile.
- `src/retrieval_lab/evaluation.py` — dataset loader, `evaluate`, `StrategyReport`, markdown table.
- `src/retrieval_lab/ci_gate.py` — `check_regression` and the CLI used by CI.
- `sql/schema.sql`, `docker-compose.yml` — skeletons for the pgvector database.
- `ci/retrieval-eval.yml` — skeleton workflow. GitHub only runs workflows from the repository root, so
  it would be wired by copying it to `.github/workflows/retrieval-eval.yml` (the `working-directory`
  is already set to `retrieval-quality/l3-project`).
- `data/README.md` — what to put in the versioned corpus, 100+ labelled queries and baseline.
- `tests/conftest.py` — working fixtures: a two-tenant corpus, `embedder`, `store`, `reranker`,
  `text_model`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Tests marked `integration` (PostgreSQL via `docker compose up -d db`) and `live` (real LLM or rerank
API) are deselected by default (`addopts`); run them with `uv run pytest -m integration` or
`-m live`.

Deliverables outside the scaffold: the experiment report with conclusions and the error analysis.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your
design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
