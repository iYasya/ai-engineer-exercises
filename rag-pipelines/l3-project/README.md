# rag-pipelines, level 3 — Basic RAG service

The level 3 project of the `rag-pipelines` skill in the tracker.

## Project

Basic RAG as a FastAPI service over the `chunking-ingestion` corpus: FastAPI docs Markdown (`docs/en/docs` in `fastapi/fastapi`) and 5+ arXiv PDFs: (1) ingestion of Markdown and PDF with text extraction, chunking and embeddings into PostgreSQL + pgvector (reusing your `chunking-ingestion` pipeline is fine), at least 1000 chunks with metadata (document, page or section, link); (2) a changed document is re-indexed without a full rebuild, and a deleted one disappears from the index; (3) every answer has citations to source passages, the system never invents sources (every reference is checked against the chunks passed in), and it refuses honestly when there is no relevant context; (4) the user's permission filter (access groups you assign to documents) is applied in retrieval, and a test proves that chunks from a forbidden document never reach the context; (5) an eval set of 50+ questions with expected answers, 10+ of them with no answer in the corpus, with a README table of correctness (LLM judge against the expected answer), faithfulness and the rate of correct refusals, and a trace of every request logs stage latency, tokens and cost. (Paid API, ~$5 with `claude-opus-5-5`.)

**Stack:** FastAPI, PostgreSQL + pgvector (asyncpg), `pypdf`, `anthropic` Messages API (answer model
`claude-opus-5-5`, LLM judge `claude-haiku-5-5`, both set in `config.py`; optionally the Citations API),
pydantic. `ingestion.py` may wrap the `chunking-ingestion` package instead of re-implementing it.

## Scaffold

- `src/rag_service/models.py` — `Principal`, `SourceDocument`, `Chunk`, `ScoredChunk`, `Citation`, `Answer`.
- `src/rag_service/config.py` — `Settings` (answer model `model`, bulk `judge_model`; `DEFAULT_JUDGE_MODEL` is also the `AnthropicJudge` default) from `RAG_*` environment variables or `.env`; the token
  prices (`RAG_PRICE_INPUT_PER_MTOK`, `RAG_PRICE_OUTPUT_PER_MTOK`) have no default, set them from
  the current price list.
- `src/rag_service/protocols.py` — ports: `Embedder`, `Reranker`, `VectorStore`, `Generator`.
- `src/rag_service/ingestion.py` — extraction, chunking, `Indexer` (add / update / unchanged / remove).
- `src/rag_service/retrieval.py` — `Retriever` (search with the permission filter, rerank, threshold).
- `src/rag_service/context.py` — dedupe, token budget, `<document id>` rendering.
- `src/rag_service/citations.py` — citation parsing and verification against the prompt chunks.
- `src/rag_service/generation.py` — `AnthropicGenerator` and `CitationsApiGenerator`.
- `src/rag_service/service.py` — `RagService.answer`: refuse, generate, verify, regenerate, trace.
- `src/rag_service/tracing.py` — `Trace` with stage latency, tokens and cost.
- `src/rag_service/evaluation.py` — eval cases, judge port and `AnthropicJudge` stub, report;
  `eval/questions.jsonl` has two sample rows (the 50+ questions are yours).
- `src/rag_service/pgvector_store.py` — `PgVectorStore`; `sql/schema.sql` is a skeleton with TODOs.
- `src/rag_service/api.py` — request/response models and `create_app`.
- `docker-compose.yml` — PostgreSQL 17 with pgvector (`pgvector/pgvector:pg17`) for the integration tests.
- `tests/fakes.py` — working test infrastructure: `HashEmbedder`, `InMemoryVectorStore` (applies the
  ACL rule, records searches), `KeywordReranker`, `ScriptedGenerator`.
- `tests/conftest.py` — fixtures over the fakes, `scripted_client` for the Anthropic adapters.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

## Integration and live tests

`integration` tests need PostgreSQL with pgvector (`docker compose up -d db`, then apply
`sql/schema.sql`); `live` tests call the real Anthropic API (`ANTHROPIC_API_KEY`). Both are
deselected by default (`addopts = "-m 'not integration and not live'"`), so plain `uv run pytest`
needs no Docker, no key and no network:

```bash
uv run pytest -m integration
uv run pytest -m live
```

Deliverables outside the scaffold: the eval set and the README results table.

Done when no test is skipped (including `integration` and `live`) and all checks below pass.

```bash
uv sync
uv lock --check
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
