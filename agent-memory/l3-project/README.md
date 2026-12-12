# agent-memory, level 3 — Travel Agency Assistant with Memory

The level 3 project of the `agent-memory` skill in the tracker.

## Project

A travel agency assistant that remembers a client's preferences across sessions, on PostgreSQL with pgvector (Docker). Criteria: (1) after a service restart the conversation continues in the same thread with nothing lost; (2) on 10 synthetic 50-turn dialogues, each with a fact from the first 5 turns asked about at the end, the context stays within 4,000 tokens (system + running summary + last 6 turns), and a README table compares summary and truncation: correct answers out of 10 and average input tokens per call; (3) on 10 cross-session scenarios the agent uses the stored preferences, and an updated preference replaces the old one; (4) memory is isolated between users and fully deleted on request, covered by tests. (Paid API, ~$1.)

This is a standalone project. Deliverable outside the scaffold: the summary vs truncation table
(correct answers out of 10, average input tokens per call) in this README.

**Stack:** `anthropic` Messages API behind a `ChatModel` Protocol (model ids in `config.py`: `claude-opus-5-5` for the assistant,
`claude-haiku-5-5` for the bulk summariser and fact extractor),
pydantic, PostgreSQL 17 with pgvector through `psycopg` 3 and `pgvector`, testcontainers.

## Scaffold

- `src/travel_memory/config.py` — `CHAT_MODEL` and `SUMMARIZER_MODEL` ids, overridable through env.
- `src/travel_memory/models.py` — `Message`, `Fact`, `Memory`, `ScoredMemory`, `ContextBudget`.
- `src/travel_memory/protocols.py` — `ChatModel`, `Embedder`, `TokenCounter`, `ThreadStore`,
  `MemoryStore`.
- `src/travel_memory/llm.py` — `AnthropicChatModel`, the real `ChatModel` adapter (stub).
- `src/travel_memory/fakes.py` — `WordTokenCounter`, `HashEmbedder`, `ScriptedChatModel` (working
  deterministic fakes, test infrastructure).
- `src/travel_memory/schema.sql`, `db.py` — `messages` table given, `memories` table left as a TODO;
  `connect` and `apply_schema` stubs.
- `src/travel_memory/threads.py` — `PostgresThreadStore` (short-term memory).
- `src/travel_memory/context.py` — `ContextBuilder`: `truncate`, `summarize`, `clear_tool_results`.
- `src/travel_memory/extraction.py` — `FactExtractor`.
- `src/travel_memory/scoring.py` — `cosine`, `recency`, `combine`, `rank`, `score_memory`.
- `src/travel_memory/memories.py` — `PostgresMemoryStore` (upsert, search, forget).
- `src/travel_memory/agent.py` — `TravelAgent.reply`, `end_session`, `forget_me`.
- `tests/conftest.py` — fakes as fixtures, `long_dialogue(turns, variant)` (10 variants, each with a different destination and padded
  turns so 50 turns really exceed 4,000 words), and `database_url` / `conn` for a
  real PostgreSQL.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.
A real embedding adapter is yours to add; the default tests only ever use the fakes, and only the
`live` test uses `AnthropicChatModel`.

## Markers

`integration` (needs PostgreSQL with pgvector) and `live` (real Anthropic API) are deselected by
default (`addopts = "-m 'not integration and not live'"`). To run them:

```bash
# Docker via testcontainers (pgvector/pgvector:pg17)
uv run pytest -m integration
# or an existing throwaway database (tables are truncated, never point at real data)
DATABASE_URL=postgresql://user:pass@localhost:5432/travel uv run pytest -m integration
ANTHROPIC_API_KEY=... uv run pytest -m live
```

Done when no test is skipped (including `integration`) and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format . && uv run ruff check .
uv run mypy
uv run pytest
uv run pytest -m integration
```
