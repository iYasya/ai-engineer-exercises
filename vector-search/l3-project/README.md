# vector-search, level 3 — Tenant-aware vector search on pgvector

The level 3 project of the `vector-search` skill in the tracker.

## Project

A vector search service on PostgreSQL and pgvector: (1) a top-k endpoint with tenant and
document-type filters returns exactly k results when the data has enough of them; (2) a benchmark
script reports recall@10 against exact search and p95 latency for at least three index
configurations on 100k+ vectors; (3) an Alembic migration creates the extension, the table and the
HNSW index with `CREATE INDEX CONCURRENTLY`; (4) integration tests on a real PostgreSQL with pgvector
in a container check that one tenant never sees another tenant's vectors.

**Stack:** PostgreSQL + pgvector, `psycopg` 3 with `pgvector-python`, FastAPI, Alembic, NumPy, pydantic.

## Scaffold

- `src/vector_search/models.py` — `Chunk`, `SearchRequest`, `SearchHit`, `SearchResponse`, `EMBEDDING_DIM`.
- `src/vector_search/store.py` — the `VectorStore` protocol and the `PgVectorStore` stub.
- `src/vector_search/fakes.py` — `InMemoryVectorStore`, an exact NumPy cosine store (test
  infrastructure, already working; the reference for unit tests).
- `src/vector_search/api.py` — `create_app(store)` and the `POST /search` contract.
- `src/vector_search/bench.py` — `IndexConfig`, `BenchResult`, `recall_at_k`, `p95`, `run_benchmark`,
  `render_report`, `main`.
- `alembic.ini`, `migrations/env.py`, `migrations/versions/0001_chunks.py` — skeletons with TODOs.
- `tests/conftest.py` — working fixtures: seeded `store` (two tenants, two doc types), `query_vector`,
  `rng`, `dsn`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

## Database

Not started by the scaffold. Run PostgreSQL with pgvector yourself (for example the `pgvector/pgvector`
image in your own container), then `export VECTOR_SEARCH_DSN=postgresql://user:pass@localhost:5432/db`
and `uv run alembic upgrade head`.

## Markers

`integration` (needs `VECTOR_SEARCH_DSN`) is deselected by default via `addopts`. Run it with
`uv run pytest -m integration -o addopts=""`. API, benchmark maths and fake-store tests are unit tests.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
