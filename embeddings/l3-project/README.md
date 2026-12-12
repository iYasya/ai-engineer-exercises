# embeddings, level 3 — Semantic Search over a Document Corpus

The level 3 project of the `embeddings` skill in the tracker.

## Project

Semantic search over a corpus of 500-1000 documents as a CLI or HTTP service: (1) embeddings are
computed in batches with retries on rate limits and stored locally with the document `id`, model name
and dimensionality, and a rerun recomputes only new or changed documents (a cache keyed by the hash of
`(text, model, dimensions)`, verified by a test); (2) cosine similarity and top-k search are
implemented by hand, and a test checks the scores against a reference implementation; (3) a query
encoded with a different model than the index is rejected; (4) keyword search (BM25) works through the
same interface, and a report on 30+ labelled queries compares keyword and semantic search with at
least two embedding models by hit rate@5, MRR, latency and price, with examples where each approach
wins.

**Stack:** NumPy, `rank-bm25`, pydantic; hosted embeddings (OpenAI or Voyage) behind a Protocol in the
optional `api` extra; local `sentence-transformers` in the optional `local` extra (pulls torch).

## Scaffold

- `src/semantic_search/models.py` — `Document`, `SearchHit`, `LabelledQuery`, `IndexMeta`.
- `src/semantic_search/embedders.py` — `Embedder` Protocol, `RateLimitError`, `FakeEmbedder` (working
  deterministic fake with `fail_next(n)`, test infrastructure), `OpenAIEmbedder` and
  `SentenceTransformerEmbedder` stubs (lazy imports).
- `src/semantic_search/batching.py` — `embed_in_batches` with retry.
- `src/semantic_search/store.py` — `content_key`, `save_index`/`load_index`, `build_index` (incremental).
- `src/semantic_search/similarity.py` — hand-written `cosine_similarity` and `top_k`.
- `src/semantic_search/search.py` — `Searcher` Protocol, `SemanticSearcher`, `Bm25Searcher`,
  `ModelMismatchError`.
- `src/semantic_search/evaluation.py` — hit rate@k, MRR, `evaluate`, `winners`, `render_report`.
- `src/semantic_search/cli.py` — argparse entry point (`semantic-search`).
- `tests/conftest.py` — `documents`, `labelled_queries`, `embedder`, `index_dir` fixtures.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Markers: `live` (real embedding API, needs a key) and `heavy` (local model, needs
`uv sync --extra local`) are deselected by default via `addopts`; run them with `-m live` / `-m heavy`.
The `local` extra is not in `uv.lock`'s default sync; install it explicitly.

Deliverables outside the scaffold: the 30+ labelled queries file, the generated comparison report and
the model-choice write-up.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
