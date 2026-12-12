# tool-calling, level 3 — CRM Assistant

The level 3 project of the `tool-calling` skill in the tracker.

## Project

A CRM Assistant over the scaffold's seeded CRM (`FakeCrm.seeded()`) with tools `find_customer`,
`get_customer_orders`, `get_order_status`, `create_support_ticket` and `search_products`: (1) every
tool's arguments are validated with Pydantic before execution, and invalid arguments or an unknown
tool go back to the model as an error tool result without running anything; (2) the current user's
permissions come from the session and are checked in code, not in the prompt, and a request for
another user's customer returns an access error; (3) a repeated `create_support_ticket` call with
the same idempotency key creates no duplicate; (4) every tool has a 2 s timeout, reads are retried
up to 3 times and writes only with an idempotency key, and errors go back to the model as a tool
result without breaking the conversation; (5) every tool call is logged (name, arguments, duration,
result), parallel tool calls all get their results in one message, and the loop has a step limit;
(6) the assistant handles a multi-step scenario (find customer → orders → status → ticket), covered
by tests with a mocked model.

**Stack:** `anthropic` Messages API with tools, pydantic. Default model `claude-opus-5-5` (the main
agent role), set in `config.py`: it always thinks (thinking counts toward `max_tokens`, 16000 by
default), takes `effort` instead of `temperature`, and rejects a forced `tool_choice`.

## Scaffold

- `src/crm_assistant/config.py` — model id (`CRM_ASSISTANT_MODEL`), `max_tokens` and effort constants.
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
