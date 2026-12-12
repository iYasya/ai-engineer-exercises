# multimodal-retrieval, level 3 — Multimodal product search

The level 3 project of the `multimodal-retrieval` skill in the tracker.

## Project

Multimodal search over a product catalogue: (1) a text query (Ukrainian and English) and a photo
query return products from a 10k+ catalogue in pgvector, with p95 latency measured; (2) an eval set
of 100 queries with relevance labels gives Recall@10 for search over images, over VLM captions and
for rank fusion, and the configuration is chosen by those numbers; (3) near-duplicate photos are
clustered at indexing time with a threshold tuned on labelled pairs; (4) image preprocessing at
index and query time is identical (the model's own transform, EXIF orientation), checked by a test.

**Stack:** open_clip (`ViT-B-32` or a SigLIP 2 model) via the optional `ml` extra, PostgreSQL +
pgvector (psycopg), Pillow, numpy, VLM captions through the `anthropic` SDK (default model
`claude-opus-5-5`), pydantic.

## Scaffold

- `src/catalog_search/models.py` — `Product`, `Hit`, `SearchConfig`, `LabelledQuery`,
  `LabelledPair`, `EvalReport`.
- `src/catalog_search/embedding.py` — `MultimodalEmbedder` / `TextEmbedder` protocols;
  `HashingEmbedder` and `make_test_image` (EXIF-tagged JPEGs) are working test infrastructure;
  `OpenClipEmbedder` is a stub (lazy imports); a second, multilingual instance is the real
  caption `TextEmbedder`.
- `src/catalog_search/preprocess.py` — `load_image`, `prepare_image` stubs.
- `src/catalog_search/store.py` — `VectorStore` protocol, `InMemoryStore` (working, exact cosine),
  `PgVectorStore` and `SCHEMA_SQL` skeleton.
- `src/catalog_search/captions.py` — `Captioner` protocol, `FakeCaptioner` (working),
  `ClaudeCaptioner` stub.
- `src/catalog_search/indexer.py` — `index_catalog`, `IndexReport`.
- `src/catalog_search/search.py` — `rrf_fuse`, `CatalogSearcher`.
- `src/catalog_search/evaluate.py` — Recall@k, config comparison and choice, percentile, latency.
- `src/catalog_search/dedup.py` — `cluster_near_duplicates`, `tune_threshold`.
- `tests/conftest.py` — `embedder`, `store`, `catalog` fixtures; `tests/test_*.py` — a test plan,
  every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your
design needs it. The 100-query eval set with relevance labels, the 10k+ catalogue and the labelled
duplicate pairs are data you build yourself (a results table or a short write-up of the chosen
configuration is a deliverable outside the scaffold).

Markers, all deselected by default (`addopts`): `integration` needs PostgreSQL with pgvector
(`CATALOG_SEARCH_DSN`; start it yourself), `heavy` needs `uv sync --extra ml` and downloads model
weights, `live` calls the Anthropic API. Run one with `uv run pytest -m integration`.

The `ml` extra (open_clip_torch, torch) is resolved in `uv.lock`, but the default `uv sync` does not
install it, so the checks below work without a GPU or large downloads.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
