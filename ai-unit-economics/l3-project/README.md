# ai-unit-economics, level 3 — Unit economics of an AI feature

The level 3 project of the `ai-unit-economics` skill in the tracker.

## Project

Unit economics for the agent-architecture support agent as a SaaS feature: (1) a cost-per-successful-task model from its eval run logs (agent-architecture Task 6 or the L3 project runs) with a breakdown by component (LLM calls with retries, retrieval, infrastructure, human review) and the top 2 drivers with their share; (2) on 1,000 synthetic users (Task 3), a margin table for the $20 and $50 plans, the per-user cost distribution (p50, p90, p99, max, top-1% share) and the monthly task count at which a user becomes unprofitable; (3) monthly per-user and per-plan budgets with a soft limit (a warning, a smaller model) and a hard limit (a block with an upgrade offer), covered by tests; (4) a pricing proposal (seat, credits or hybrid) with a table of margin per plan for a +/-50% model price change and 3x usage by the top decile.

**Stack:** pydantic, stdlib (`sqlite3` for the durable budget store). No LLM calls and no billing API:
the project works on the agent's call logs, and credit usage goes to the `MeterSink` protocol
(`FakeMeterSink` in tests).

## Scaffold

- `src/unit_economics/models.py` — `LogEntry` (token fields as in Anthropic `usage`, cache reads and
  writes separate), `TaskOutcome`, `Component`.
- `src/unit_economics/pricing.py` — `PriceTable`, `ModelPrice` (no default prices: you fill them in,
  cache-read and cache-write rates included).
- `src/unit_economics/task_cost.py` — `load_logs`, `build_cost_report`, `top_cost_drivers`, `explain_gap`.
- `src/unit_economics/distribution.py` — per-user monthly cost, `percentile`, `summarize` (top 1% share).
- `src/unit_economics/margin.py` — `Plan`, `plan_margin`, break-even helpers.
- `src/unit_economics/budget.py` — `BudgetPolicy` (per-user and plan-wide limits), `BudgetEnforcer`,
  `BudgetStore`, `InMemoryBudgetStore` (working, thread-safe test double), `SqliteBudgetStore` (stub).
- `src/unit_economics/credits.py` — credit pricing, `MeterSink`, `FakeMeterSink` (working test double),
  `report_usage`.
- `src/unit_economics/sensitivity.py` — `Scenario`, `run_scenario`, `default_scenarios`.
- `data/` — put the logs here: the agent-architecture eval runs (JSONL, one call or outcome per line;
  document the shape in `load_logs`), plus the 1,000 synthetic users from Task 3.
- `tests/conftest.py` — a small seeded log set, a test-only price table, policy, store and sink fixtures
  (working test infrastructure).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Outside the scaffold (deliverables you write yourself): the margin table for the $20 and $50 plans, the
cost-distribution chart, and the pricing proposal document (seat, credits or hybrid) with the
sensitivity tables.

The SQLite store tests use a temp file and run by default. No test needs the network.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
