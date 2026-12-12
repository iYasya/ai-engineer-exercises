# multi-agent, level 3 — Research Agent System

The level 3 project of the `multi-agent` skill in the tracker.

## Project

A Research Agent System of three agents under a supervisor: a researcher gathers information from
documents and the web, an analyst analyses the data, and a writer produces a report with source
references. Criteria: (1) the README has a diagram of how the agents interact and a justification of
why a multi-agent architecture is needed here rather than a simple workflow, backed by a comparison
with a single-agent baseline on at least 15 questions by quality, cost and latency; (2) the state is
saved after every step, and an unfinished task resumes after a restart without repeating completed
steps; (3) limits on steps, tokens, cost and delegation depth are enforced in code, infinite
delegation is impossible, and when a budget runs out a flagged partial result is returned; (4) an
agent error or timeout is handled with a retry or degradation rather than failing the whole run; (5)
every run has an execution trace with the agent tree, tool calls, tokens and cost per agent, and the
final report is sent only after human approval.

**Stack:** `anthropic` Messages API (default model `claude-opus-5-5`), pydantic, `asyncio`, SQLite
(stdlib) for durable state.

## Scaffold

- `src/research_system/models.py` — `AgentRequest`, `AgentResult`, `StepRecord`, `RunState`, `Report`,
  `StopReason` (already defined; change them if your design needs it).
- `src/research_system/budget.py` — `Budget`, `Pricing`, `cost_usd`, `check_budget`.
- `src/research_system/store.py` — `RunStore` protocol, `InMemoryRunStore` (working, with a simulated
  crash hook), `SqliteRunStore` (stub).
- `src/research_system/tools.py` — `SearchTool` protocol, `FakeDocumentSearch` (working, with
  `fail_next`), `WebSearch` (stub).
- `src/research_system/agents.py` — `AgentRunner` protocol, `AgentError` (a failure that carries
  the usage it spent), `AnthropicAgentRunner` (stub),
  `ScriptedRunner` (working test fake).
- `src/research_system/resilience.py` — `RetryPolicy`, `invoke`: timeout, retry, degradation.
- `src/research_system/supervisor.py` — `Supervisor.run`, `resume`, `trace`.
- `src/research_system/tracing.py` — `ExecutionTrace`, `build_trace`, `render_tree`.
- `src/research_system/approval.py` — `ApprovalGate`, `ReportSender` protocols; `ScriptedApproval` and
  `RecordingSender` (working fakes).
- `src/research_system/evaluation.py` — `quality_score`, `summarise`, `compare`,
  `supervisor_system` and the `SingleAgentBaseline` (stubs) for the 15-question comparison.
- `tests/conftest.py` — `result`, `deps`, `store`, `sender`, `sleep`, `docs`, `question_set` fixtures.
- `tests/test_*.py` — a test plan: every test is skipped until you write it; one file per criterion.

Stubs raise `NotImplementedError`; their contract is in the docstrings.

Outside the scaffold (deliverables you write yourself): the README diagram of the agent interaction,
the written multi-agent vs workflow justification, and the 15-question comparison table. The only test
that calls the real API is marked `live` and is deselected by default (`uv run pytest -m live`).

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
