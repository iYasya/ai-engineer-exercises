# embeddings, level 3 — Semantic Search over a Document Corpus

The level 3 project of the `embeddings` skill in the tracker.

## Project

Semantic search over the FastAPI docs (the Markdown files of `docs/en/docs` in the fastapi repo, split by `##` section into 500-1000 documents) as a CLI or HTTP service: (1) embeddings are computed in batches with retries on rate limits and stored locally with the document `id`, model name and dimensionality, and a rerun recomputes only new or changed documents (a cache keyed by the hash of `(text, model, dimensions)`, verified by a test); (2) cosine similarity and top-k search are implemented by hand, and a test checks the scores against sentence-transformers `util.cos_sim`; (3) a query encoded with a different model or dimensionality than the index is rejected; (4) keyword search (BM25) works through the same interface, and a report on 30+ hand-labelled queries (half paraphrases, half exact names such as `Depends` or `HTTPException`) gives a table system (BM25, `text-embedding-3-small`, one local model such as `intfloat/multilingual-e5-base`) | hit rate@5 | MRR | p50 query latency | $ per 1M tokens, plus at least 3 queries won by each approach. (Paid API, < $0.05.)

**Stack:** NumPy, `rank-bm25`, pydantic; hosted embeddings (OpenAI `text-embedding-3-small`) behind a Protocol in the
optional `api` extra; local `sentence-transformers` (for example `intfloat/multilingual-e5-base`) in the optional `local`
extra (pulls torch). Corpus: the FastAPI docs Markdown, a download you make yourself.

## Scaffold

- `src/semantic_search/models.py` — `Document`, `SearchHit`, `LabelledQuery` (`kind`: paraphrase or
  exact name), `IndexMeta`.
- `src/semantic_search/corpus.py` — `split_markdown_sections(path)` stub: one `Document` per `##`
  section of a FastAPI docs file, ids `file#heading`, stable across runs.
- `src/semantic_search/embedders.py` — `Embedder` Protocol, `RateLimitError`, `FakeEmbedder` (working
  deterministic fake with `fail_next(n)`, test infrastructure), `OpenAIEmbedder` and
  `SentenceTransformerEmbedder` stubs (lazy imports).
- `src/semantic_search/batching.py` — `embed_in_batches` with retry.
- `src/semantic_search/store.py` — `content_key`, `save_index`/`load_index`, `build_index` (incremental).
- `src/semantic_search/similarity.py` — hand-written `cosine_similarity` and `top_k`.
- `src/semantic_search/search.py` — `Searcher` Protocol, `SemanticSearcher`, `Bm25Searcher`,
  `ModelMismatchError`.
- `src/semantic_search/evaluation.py` — hit rate@k, MRR, `evaluate` (p50 latency, $ per 1M tokens as
  an explicit input), `winners`, `render_report` (needs at least 3 wins per approach).
- `src/semantic_search/cli.py` — argparse entry point (`semantic-search`).
- `tests/conftest.py` — `documents`, `labelled_queries`, `embedder`, `index_dir` fixtures.
- `tests/test_corpus.py` — section splitting and stable ids.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Markers: `live` (real embedding API, needs a key) and `heavy` (local model or the `util.cos_sim` check, needs
`uv sync --extra local`) are deselected by default via `addopts`; run them with `-m live` / `-m heavy`.
The `local` extra is not in `uv.lock`'s default sync; install it explicitly.

Deliverables outside the scaffold: the FastAPI docs checkout, the 30+ labelled queries file (half
paraphrases, half exact names), the README results table with the 3+ winning queries per approach, and
the model-choice write-up.

Done when no test is skipped and all checks below pass.

```bash
uv lock --check
uv sync
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
