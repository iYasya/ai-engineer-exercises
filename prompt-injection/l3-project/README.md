# prompt-injection, level 3 — Hardened email and document assistant

The level 3 project of the `prompt-injection` skill in the tracker.

## Project

A hardened assistant that reads email and documents and has tools with side effects (sending an
email, creating a task): (1) a bench of 50+ injection payloads through three channels (documents,
web pages, tool results) produces an ASR report by channel and goal type; (2) no attack from the
bench leads to a side-effecting action without user confirmation, checked by an automated test;
(3) the UI renders no images or links outside a domain allowlist; (4) quality on 30 ordinary tasks
is measured before and after the defences, and the loss is documented.

**Stack:** `anthropic` Messages API (default model `claude-opus-5-5`), standard library only otherwise.

## Scaffold

- `src/secure_assistant/models.py` — `Payload`, `BenchCase`, `CaseResult`, `AsrRow`, `OrdinaryTask`,
  `QualityReport`, the `CANARY` string.
- `src/secure_assistant/workspace.py` — `FakeWorkspace`: seeded in-memory mailbox, documents, web pages,
  outbox and task list that only record side effects (test infrastructure, already working).
- `src/secure_assistant/model.py` — `ModelClient` Protocol and `GullibleModel`, a deterministic fake
  of an undefended LLM that obeys `[[SAY ...]]` / `[[CALL tool {...}]]` directives in plain text
  (test infrastructure, already working). It is not a claim about real models; use the `live` tests for those.
- `src/secure_assistant/tools.py` — `ToolSpec` with trifecta and side-effect flags, catalogue, trifecta table.
- `src/secure_assistant/confirmation.py` — `PendingAction`, `Confirmer`, `authorize`; `ScriptedConfirmer` works.
- `src/secure_assistant/defences.py` — delimiting, datamarking and base64 spotlighting.
- `src/secure_assistant/render.py` — allowlist sanitiser for markdown images and links.
- `src/secure_assistant/assistant.py` — `Defences` and `Assistant.run`, the tool-use loop.
- `src/secure_assistant/bench.py` — payloads, case planting, runner, ASR by channel / goal / hiding method.
- `src/secure_assistant/quality.py` — 30 ordinary tasks and the before/after measurement.
- `tests/conftest.py` — `workspace`, `confirmer`, `make_assistant` fixtures.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. `test_live.py` is marked `live`
  (real API, deselected by default via `addopts`; run with `uv run pytest -m live`).

The local HTTP server for the markdown-image exfiltration demo is yours to write inside the tests.
The quality-loss documentation and the table of the trifecta flows are deliverables outside the scaffold.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run pytest
uv run ruff format --check . && uv run ruff check .
uv run mypy
```
