# graph-rag, level 3 — GraphRAG over a document corpus

The level 3 project of the `graph-rag` skill in the tracker.

## Project

GraphRAG over a corpus of 200+ related documents (for example, company news, an internal wiki or
court decisions): (1) the pipeline extracts entities and relations with a fixed schema, does entity
resolution and updates the graph incrementally when a document changes, without rebuilding
everything; (2) three retrieval modes behind one interface: plain vector RAG, graph-based (local and
global search) and hybrid; (3) an eval set of 60+ questions split into single-hop, multi-hop and
global, with a report of answer quality (LLM-as-judge calibrated on manual labels) per mode and
question type; (4) a report with the latency of each mode, the cost of indexing and updates, and a
conclusion on which questions make the graph pay off.

**Stack:** Neo4j (Cypher) behind a `GraphStore` protocol, `anthropic` Messages API (default model
`claude-opus-5-5`) behind an `LLM` protocol, pydantic structured output, an embedder and vector store
behind protocols. The corpus is yours to choose; none is shipped.

## Scaffold

- `src/graphrag_lab/models.py` — dataclasses and pydantic models (`Document`, `Chunk`, `Entity`,
  `Relation`, `GraphSchema`, `ExtractionResult`, `Community`, `Usage`, `Answer`, `RetrievalMode`).
- `src/graphrag_lab/protocols.py` — `LLM`, `Embedder`, `VectorStore`, `GraphStore` (with per-document
  provenance, the basis of incremental updates).
- `src/graphrag_lab/fakes.py` — `ScriptedLLM`, `HashEmbedder`, `InMemoryVectorStore`,
  `InMemoryGraphStore` (dict-based) — test infrastructure, already working.
- `src/graphrag_lab/llm.py` — `AnthropicLLM` stub. `neo4j_store.py` — `Neo4jGraphStore` stub
  (needs the `neo4j` extra).
- `src/graphrag_lab/extraction.py` — chunking and schema-bound extraction.
- `src/graphrag_lab/resolution.py` — normalisation, `find_merges`, `resolve`.
- `src/graphrag_lab/indexer.py` — `GraphIndexer.index/update/delete`, `IndexReport`.
- `src/graphrag_lab/communities.py` — community detection and summaries.
- `src/graphrag_lab/retrieval.py` — `VectorRetriever`, `LocalGraphRetriever`, `GlobalGraphRetriever`,
  `HybridRetriever`, `RagService`.
- `src/graphrag_lab/evals.py` — eval set loading and checks, judge, calibration, `run_eval`.
- `src/graphrag_lab/report.py` — cost, percentiles, latency, markdown report.
- `docker-compose.yml` — a Neo4j skeleton for the integration tests (nothing is started by the scaffold).
- `tests/conftest.py` — `schema`, `graph`, `vectors`, `embedder`, `docs` fixtures on the fakes.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Deliverables outside the scaffold: the 200+ document corpus, the 60+ question eval set with manual
labels, and the written report and conclusion.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Tests never use the network. `test_neo4j_integration.py` is marked `integration` (needs
`docker compose up -d` and `uv sync --extra neo4j`), `test_live.py` is marked `live` (real API, costs
money). Both are deselected by default via `addopts`; run them with `uv run pytest -m integration`
or `-m live`.

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
