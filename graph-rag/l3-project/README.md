# graph-rag, level 3 — GraphRAG over a document corpus

The level 3 project of the `graph-rag` skill in the tracker.

## Project

GraphRAG over 200+ related English Wikipedia articles about AI companies, their founders and products (task 2's 30 articles extended through the MediaWiki API or the `wikimedia/wikipedia` HF dataset), with Neo4j in Docker: (1) the pipeline extracts entities and relations with a fixed schema, does entity resolution and updates the graph incrementally when a document changes, without rebuilding everything; (2) three retrieval modes behind one interface: plain vector RAG, graph-based (local search and global search over community summaries) and hybrid; (3) an eval set of 60+ questions, 20+ of each type (single-hop, multi-hop, global), and a table mode | question type | share correct by LLM-as-judge, where the judge is calibrated on 30+ manually labelled answers and its agreement with them (and Cohen's kappa) is recorded; (4) a table mode | p50 latency | p95 latency, the cost of indexing the whole corpus and of updating one document ($ and tokens), and a conclusion on which question types make the graph pay off. (Paid API, ~$2–5 with `claude-haiku-5-5` for extraction, summaries and answers and `claude-opus-5-5` for the judge; ~$20+ with Opus everywhere.)

**Stack:** Neo4j (Cypher) behind a `GraphStore` protocol, `anthropic` Messages API behind an `LLM` protocol with one model per role (`config.py`: extraction,
summary and answer default to `claude-haiku-5-5`, the judge to `claude-opus-5-5`), pydantic structured
output, an embedder and vector store behind protocols. The corpus is the Wikipedia set above; none is
shipped and nothing is downloaded by the tests.

## Scaffold

- `src/graphrag_lab/models.py` — dataclasses and pydantic models (`Document`, `Chunk`, `Entity`,
  `Relation`, `GraphSchema`, `ExtractionResult`, `Community`, `Usage`, `Answer`, `RetrievalMode`).
- `src/graphrag_lab/protocols.py` — `LLM`, `Embedder`, `VectorStore`, `GraphStore` (with per-document
  provenance, the basis of incremental updates).
- `src/graphrag_lab/fakes.py` — `ScriptedLLM`, `HashEmbedder`, `InMemoryVectorStore`,
  `InMemoryGraphStore` (dict-based) — test infrastructure, already working.
- `src/graphrag_lab/config.py` — `ModelSettings`: the model id per role (`LLMRole`), env-overridable.
- `src/graphrag_lab/llm.py` — `AnthropicLLM` stub (`for_role` builds one per role). `neo4j_store.py` — `Neo4jGraphStore` stub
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

Deliverables outside the scaffold: the 200+ article corpus, the 60+ question eval set (20+ per type)
with 30+ manually labelled answers, and the README tables (accuracy per mode and question type, latency,
costs) with the conclusion.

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
