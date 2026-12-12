# search-relevance, level 3 — Product search on OpenSearch

The level 3 project of the `search-relevance` skill in the tracker.

## Project

A product or document search service on OpenSearch: (1) a mapping with custom analyzers and synonyms,
where synonym changes are applied without downtime; (2) hybrid BM25 + k-NN search through a search
pipeline with normalization and tuned weights, plus attribute filters that do not affect the score;
(3) a judgment list of 50+ queries with relevance grades 0–3 and a script that computes nDCG@10 (own
implementation or the Ranking Evaluation API) before and after every change, with a table of changes
in the README; (4) a mapping change is rolled out through a new index and an atomic alias switch, and
a load test confirms that no request failed during the switch.

**Stack:** OpenSearch 3 (`opensearch-py`), pydantic. Embeddings sit behind an `Embedder` callable;
tests use a deterministic hashed bag-of-words, no LLM or network.

## Scaffold

- `src/product_search/models.py` — `Product`, `Filters`, `SearchRequest`, `Hit`, `SearchMode`.
- `src/product_search/engine.py` — `SearchEngine` Protocol, `FakeSearchEngine` (in-memory; reads the
  text, vector, `term`/`terms`/`range` filters and `size` out of a real query-DSL body; alias
  switching, reindex and count over an index or alias, `fail_next(n, only=...)`, records every
  search), `fake_embedding`, `seeded_catalog` (test infrastructure, already working; it does not
  emulate analyzers, BM25 or normalisation).
- `src/product_search/opensearch_engine.py` — the real engine stub over `opensearch-py`.
- `src/product_search/mapping.py` — `index_body`: analyzers, synonyms, multi-fields, `knn_vector`.
- `src/product_search/synonyms.py` — `SynonymManager` (validate, atomic file write, refresh).
- `src/product_search/queries.py` — bool, k-NN, hybrid query builders and the pipeline body.
- `src/product_search/service.py` — `SearchService.search` over BM25 / k-NN / hybrid.
- `src/product_search/evaluation.py` — judgments, `ndcg_at_k`, `evaluate`, `tune_hybrid_weights`,
  change table.
- `src/product_search/rollout.py` — `switch_alias`, `rollout`, `LoadTest`.
- `docker-compose.yml` and `data/` — OpenSearch skeleton, synonym file and a one-line judgment sample.
- `tests/conftest.py` — `engine` (seeded fake behind alias `products`) and `service` fixtures.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. Tests marked
  `integration` need `docker compose up -d` and are deselected by default (`uv run pytest -m integration`).

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Outside the scaffold: the README table of changes with nDCG@10 per step is your deliverable.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
