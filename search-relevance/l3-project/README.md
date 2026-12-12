# search-relevance, level 3 — Product search on OpenSearch

The level 3 project of the `search-relevance` skill in the tracker.

## Project

A product search service on OpenSearch (Docker, single node) over the Amazon ESCI catalogue (English part) from task 2: (1) a mapping with custom analyzers and synonyms, where synonym changes are applied without downtime; (2) hybrid BM25 + k-NN search (`all-MiniLM-L6-v2` embeddings from task 6) through a search pipeline with normalization and weights tuned on the judgment list, plus `price`, `in_stock` and `brand` filters that do not affect the score; (3) a judgment list of 50+ ESCI queries with grades 0–3 taken from the ESCI labels (Exact 3, Substitute 2, Complement 1, Irrelevant 0), with all their judged products in the index, and a script that computes nDCG@10 (own implementation or the Ranking Evaluation API) before and after every change, with a README table change | nDCG@10 | delta; (4) a mapping change is rolled out through a new index and an atomic alias switch, and a script that queries the alias every 50 ms during the reindex and the switch reports 0 errors and 0 empty responses.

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
- `src/product_search/evaluation.py` — judgments, `grade_from_esci_label`, `ndcg_at_k`, `evaluate`,
  `tune_hybrid_weights`, change table.
- `src/product_search/rollout.py` — `switch_alias`, `rollout`, `LoadTest` (polls every 50 ms, counts
  errors and empty responses).
- `docker-compose.yml` and `data/` — OpenSearch skeleton, synonym file, a one-line judgment sample and
  `data/README.md` (how to build `judgments.jsonl` from the ESCI `esci_label` column).
- `tests/conftest.py` — `engine` (seeded fake behind alias `products`) and `service` fixtures.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. Tests marked
  `integration` need `docker compose up -d` and are deselected by default (`uv run pytest -m integration`).

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Outside the scaffold: the README table `change | nDCG@10 | delta` is your deliverable (criterion 3).

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
