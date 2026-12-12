# agent-architecture, level 3 — Customer Support Agent

The level 3 project of the `agent-architecture` skill in the tracker.

## Project

A Customer Support Agent over the tool-calling project's CRM Assistant orders (or the Task 1 SQLite orders) and the 10 Markdown FAQ files from Task 7: (1) the agent takes a customer request, determines the category, finds the answer in the FAQ through keyword search (or vector search if you have done vector-search), checks the order with `get_order` when needed, drafts the reply and creates a ticket in a `tickets` table when the issue is not resolved; (2) the logic is a state graph (LangGraph or your own) with state persisted in PostgreSQL (Docker), and a run resumes from the same step after a process restart; (3) every run has a step and token budget, loop control and an explicit stop reason, and a failure of a single tool does not break the workflow; (4) critical actions (refunds, order changes) run only after human approval through an interrupt; (5) on 20 test scenarios with an expected end state (as in Task 6), each run 3 times, the agent reaches the correct end state in at least 80% of runs, and a README table compares it with the Task 1 fixed workflow by success rate, average cost per run in $ and p50/p95 latency. (Paid API, ~$3–8.)

**Stack:** `anthropic` Messages API (model ids in `config.py`: `claude-opus-5-5` for the agent,
`claude-haiku-5-5` for the bulk classifier, both overridable through env), pydantic, `psycopg` for
PostgreSQL. LangGraph is optional: the scaffold assumes your own small graph runner, but `nodes.py`
works as LangGraph nodes too (add the dependency yourself).

## Scaffold

- `src/support_agent/config.py` — model ids (`AGENT_MODEL`, `CLASSIFIER_MODEL`) read from env, with the
  defaults above. No model id appears inline in a call.
- `src/support_agent/models.py` — `AgentState` (JSON-serialisable run state), `PendingAction`,
  status and stop-reason literals.
- `src/support_agent/backends.py` — `KnowledgeBase` (keyword search over the Task 7 FAQ files; copy your 10 Markdown files into `data/faq/` — the folder is not shipped — and load them with `from_directory(Path("data/faq"))`), `FakeOrdersApi`
  (records executed critical writes, `fail_next(n)`), `FakeHelpdesk`: test infrastructure, already working.
- `src/support_agent/checkpoint.py` — `Checkpointer` protocol, a working `InMemoryCheckpointer` for unit
  tests, and a `PostgresCheckpointer` stub with `SCHEMA_SQL` to fill in.
- `src/support_agent/budget.py` — `Budget`, `check_limits`, `canonical_call`.
- `src/support_agent/nodes.py` — `Deps`, the node functions and the `route` conditional edge.
- `src/support_agent/agent.py` — `SupportAgent.start` / `resume`, `Decision`.
- `src/support_agent/workflow.py` — `run_fixed_workflow`, the non-agentic baseline.
- `src/support_agent/evaluation.py` — `Scenario`, empty `SCENARIOS` (you write the 20), `RunResult`,
  `Runner`, `Pricing`, `run_cost_usd`, `evaluate`, `meets_threshold` (the 80% check), `latency_percentile`, `format_comparison_table`.
- `tests/conftest.py` — `scripted_client` (the model is always a scripted fake), `text_reply`, fixtures
  for the backends and the checkpointer.
- `tests/test_*.py` — a test plan, one file per criterion: every test is skipped until you write it.
- `docker-compose.yml` — a PostgreSQL skeleton for the integration tests. Nothing starts it for you.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your
design needs it.

Markers, deselected by default through `addopts`:

- `integration` — needs PostgreSQL (`docker compose up -d postgres`, DSN in `SUPPORT_AGENT_DSN`);
  run with `uv run pytest -m integration`.
- `live` — calls the real Anthropic API (`ANTHROPIC_API_KEY`, ~$3–8); run with `uv run pytest -m live`.
  The 20 scenarios x 3 runs and the 80% assertion live here.

Deliverable outside the scaffold: the agent-vs-workflow comparison table in this README, with the
columns success rate, average cost per run in $, p50 latency and p95 latency, one row for the agent
and one for the Task 1 fixed workflow (`format_comparison_table` renders it from two `EvalReport`s).

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
docker compose up -d postgres && uv run pytest -m integration   # criterion 2 needs a real PostgreSQL
uv run pytest -m live                                             # criterion 5, paid API
```
