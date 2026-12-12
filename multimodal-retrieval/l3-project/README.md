# multimodal-retrieval, level 3 — Multimodal product search

The level 3 project of the `multimodal-retrieval` skill in the tracker.

## Project

Multimodal search over a product catalogue: 10k listings from Amazon Berkeley Objects (ABO; main image and English title) in pgvector: (1) a text query (Ukrainian and English) and a photo query return products, with p95 latency measured over 100 queries on the 10k index; (2) an eval set of 100 queries (40 English, their 30 Ukrainian translations, 30 photo queries that use another ABO image of the same listing) with relevance labels (for text queries, pooled from the top-20 of every configuration) gives a table configuration (image embeddings, VLM-caption embeddings, RRF fusion) | Recall@10 en | Recall@10 uk | Recall@10 photo, and the configuration is chosen by those numbers; (3) near-duplicate photos are clustered at indexing time with a threshold tuned for F1 on 200 labelled pairs (100 re-encoded/resized/cropped copies, 100 different products of the same type); (4) image preprocessing at index and query time is identical (the model's own transform, EXIF orientation), checked by a test. Ukrainian queries need a multilingual model such as SigLIP 2 (task 3). Captions come from Claude Haiku 5.5 through the Message Batches API (Paid API, ~$2.)

**Stack:** open_clip with a multilingual SigLIP 2 model (for example `ViT-B-16-SigLIP2`) via the
optional `ml` extra, PostgreSQL + pgvector (psycopg), Pillow, numpy, captions through the `anthropic`
SDK with `claude-haiku-5-5` and the Message Batches API (a bulk role; the repo default
`claude-opus-5-5` would cost ~$40-70 for 10k images), pydantic. Dataset: Amazon Berkeley Objects
(CC BY 4.0 per its bucket README; the older registry page says CC BY-NC 4.0, so cite the bucket README).

## Scaffold

- `src/catalog_search/models.py` — `Product`, `Hit`, `SearchConfig`, `LabelledQuery` (with `kind`:
  en / uk / photo), `LabelledPair`, `EvalReport` (Recall@10 per config and query kind).
- `src/catalog_search/config.py` — `Settings`: model ids (caption model `claude-haiku-5-5`,
  SigLIP 2 name), DSN; from the environment, never inline in calls (working).
- `src/catalog_search/abo.py` — `load_abo_listings(path, n=10_000)` and `load_alternate_image`
  stubs for the ABO catalogue.
- `src/catalog_search/embedding.py` — `MultimodalEmbedder` / `TextEmbedder` protocols;
  `HashingEmbedder` and `make_test_image` (EXIF-tagged JPEGs) are working test infrastructure;
  `OpenClipEmbedder` is a stub (lazy imports, multilingual SigLIP 2); a second instance (or a
  multilingual text model) is the real caption `TextEmbedder`.
- `src/catalog_search/preprocess.py` — `load_image`, `prepare_image` stubs.
- `src/catalog_search/store.py` — `VectorStore` protocol, `InMemoryStore` (working, exact cosine),
  `PgVectorStore` and `SCHEMA_SQL` skeleton.
- `src/catalog_search/captions.py` — `Captioner` protocol (`caption_many` for the batch run,
  `caption` for a query photo), `FakeCaptioner` (working, counts images and batches),
  `ClaudeCaptioner` stub (Haiku 5.5 through Message Batches).
- `src/catalog_search/indexer.py` — `index_catalog`, `IndexReport`.
- `src/catalog_search/search.py` — `rrf_fuse`, `CatalogSearcher`.
- `src/catalog_search/evaluate.py` — Recall@k, config comparison split by en / uk / photo, the
  results table, label pooling (top-20 of every config), config choice, percentile, latency.
- `src/catalog_search/dedup.py` — `cluster_near_duplicates`, `tune_threshold`, `make_duplicate_pairs` (the 100 + 100
  labelled pairs: synthetic re-encoded / resized / cropped copies and same-type negatives).
- `tests/conftest.py` — `embedder`, `store`, `catalog` fixtures; `tests/test_*.py` — a test plan,
  every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your
design needs it. Deliverables outside the scaffold: the 100-query eval set with relevance labels (40
English, their 30 Ukrainian translations, 30 photo queries; text labels pooled from the top-20 of
every configuration), the 10k-listing ABO download, and the README results table with the chosen
configuration.

Markers, all deselected by default (`addopts`): `integration` needs PostgreSQL with pgvector
(`CATALOG_SEARCH_DSN`; start it yourself), `heavy` needs `uv sync --extra ml` and downloads the SigLIP 2
weights, `live` calls the Anthropic API or needs the ABO download. Run one with `uv run pytest -m integration`.

The `ml` extra (open_clip_torch, torch) is resolved in `uv.lock`, but the default `uv sync` does not
install it, so the checks below work without a GPU or large downloads.

Done when no test is skipped and all checks below pass.

```bash
uv lock --check
uv sync
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
