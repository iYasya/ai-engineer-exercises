# agent-architecture, level 3 — Customer Support Agent

The level 3 project of the `agent-architecture` skill in the tracker.

## Project

A Customer Support Agent: (1) the agent takes a customer request, determines the problem category,
looks up the answer in the knowledge base through RAG, checks the order through an API when needed,
drafts the reply and creates a support ticket when the issue is not resolved; (2) the logic is a state
graph (LangGraph or your own) with state persisted in PostgreSQL, and a run resumes from the same step
after a process restart; (3) every run has a step and token budget, loop control and an explicit stop
reason, and a failure of a single tool does not break the workflow; (4) critical actions (refunds,
order changes) run only after human approval through an interrupt; (5) on 20 test scenarios the agent
reaches the correct end state in at least 80% of runs, and the README compares it with a fixed
workflow by success rate, cost and latency.

**Stack:** `anthropic` Messages API (default model `claude-opus-5-5`), pydantic, `psycopg` for
PostgreSQL. LangGraph is optional: the scaffold assumes your own small graph runner, but `nodes.py`
works as LangGraph nodes too (add the dependency yourself).

## Scaffold

- `src/support_agent/models.py` — `AgentState` (JSON-serialisable run state), `PendingAction`,
  status and stop-reason literals.
- `src/support_agent/backends.py` — `KnowledgeBase` (keyword search, stand-in for RAG), `FakeOrdersApi`
  (records executed critical writes, `fail_next(n)`), `FakeHelpdesk`: test infrastructure, already working.
- `src/support_agent/checkpoint.py` — `Checkpointer` protocol, a working `InMemoryCheckpointer` for unit
  tests, and a `PostgresCheckpointer` stub with `SCHEMA_SQL` to fill in.
- `src/support_agent/budget.py` — `Budget`, `check_limits`, `canonical_call`.
- `src/support_agent/nodes.py` — `Deps`, the node functions and the `route` conditional edge.
- `src/support_agent/agent.py` — `SupportAgent.start` / `resume`, `Decision`.
- `src/support_agent/workflow.py` — `run_fixed_workflow`, the non-agentic baseline.
- `src/support_agent/evaluation.py` — `Scenario`, empty `SCENARIOS` (you write the 20), `RunResult`,
  `Runner`, `Pricing`, `run_cost_usd`, `evaluate`.
- `tests/conftest.py` — `scripted_client` (the model is always a scripted fake), `text_reply`, fixtures
  for the backends and the checkpointer.
- `tests/test_*.py` — a test plan, one file per criterion: every test is skipped until you write it.
- `docker-compose.yml` — a PostgreSQL skeleton for the integration tests. Nothing starts it for you.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your
design needs it.

Markers, deselected by default through `addopts`:

- `integration` — needs PostgreSQL (`docker compose up -d postgres`, DSN in `SUPPORT_AGENT_DSN`);
  run with `uv run pytest -m integration`.
- `live` — calls the real Anthropic API (`ANTHROPIC_API_KEY`); run with `uv run pytest -m live`.

Deliverable outside the scaffold: the agent-vs-workflow comparison (success rate, cost, latency) in
this README.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
