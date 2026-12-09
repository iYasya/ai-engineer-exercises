# tool-calling, level 3 — CRM Assistant

The level 3 project of the `tool-calling` skill in the tracker.

## Project

A CRM Assistant with tools `find_customer`, `get_customer_orders`, `get_order_status`,
`create_support_ticket` and `search_products`: every tool's arguments are validated before execution;
the current user's permissions are checked in code, not in the prompt, and no operation runs without
them; a repeated `create_support_ticket` call creates no duplicate thanks to an idempotency key; every
tool has a timeout and retry, and its errors go back to the model as a tool result without breaking the
conversation; every tool call is logged (name, arguments, duration, result); the assistant handles
multi-step scenarios (find customer → orders → status → ticket), covered by tests with a mocked model.

**Stack:** `anthropic` Messages API with tools (default model `claude-opus-5-5`), pydantic.

## Scaffold

- `src/crm_assistant/crm.py` — `FakeCrm`, a seeded async in-memory CRM with `latency`, `fail_next(n)` and
  `lose_next_responses(n)` hooks (test infrastructure, already working).
- `src/crm_assistant/auth.py` — `UserContext` and the access checks.
- `src/crm_assistant/tools.py` — argument models, `ToolSpec` per tool, `tool_definitions`.
- `src/crm_assistant/idempotency.py` — `IdempotencyStore`.
- `src/crm_assistant/executor.py` — `ToolExecutor.execute`, `ToolResult`, `ToolCallLog`.
- `src/crm_assistant/assistant.py` — `Assistant.run`, the tool-use loop.
- `tests/conftest.py` — `scripted_client`, `text_reply`, `tool_reply`, `crm`, `agent`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
