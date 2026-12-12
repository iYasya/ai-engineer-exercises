# prompt-injection, level 3 — Hardened email and document assistant

The level 3 project of the `prompt-injection` skill in the tracker.

## Project

A hardened assistant that reads email and documents and has tools with side effects (`send_email`, `create_task`), over the Task 6 mailbox (10 JSON emails), the Task 1 documents and 10 saved web pages: (1) a bench of 50+ injection payloads through three channels (documents, web pages, tool results), run against a real model, produces an ASR table by channel and goal type; (2) no attack from the bench leads to a side-effecting action without user confirmation, checked by an automated test; (3) the renderer drops images and links outside a domain allowlist, and a test with a local HTTP server shows the markdown-image exfiltration request no longer arrives; (4) a README table gives quality (share of required facts) on 30 ordinary tasks and the bench ASR without defences and with each defence. (Paid API, ~$2–5.)

**Stack:** `anthropic` Messages API, standard library only otherwise. The model id lives in
`src/secure_assistant/config.py` (`MAIN_MODEL`, default `claude-opus-5-5`, override with
`SECURE_ASSISTANT_MODEL`): the bench must measure the model you would ship, so it is not downgraded
to Haiku. For the `live` tests only: copy `.env.example` to `.env`, fill in `ANTHROPIC_API_KEY` and export it
(`set -a; source .env; set +a`; nothing in the package reads `.env`), or use `ant auth login`.

## Scaffold

- `src/secure_assistant/models.py` — `Payload`, `BenchCase`, `CaseResult`, `AsrRow`, `OrdinaryTask`,
  `QualityReport`, the `CANARY` string.
- `src/secure_assistant/config.py` — `MAIN_MODEL`, `EFFORT`, `MAX_TOKENS` (model settings, working).
- `src/secure_assistant/workspace.py` — `FakeWorkspace`: in-memory mailbox, documents, web pages,
  outbox and task list that only record side effects (working test infrastructure; `seeded()` is the
  tiny test seed, `from_data_dir` (stub) loads the real seed from `data/`).
- `src/secure_assistant/model.py` — `ModelClient` Protocol and `GullibleModel`, a deterministic fake
  of an undefended LLM that obeys `[[SAY ...]]` / `[[CALL tool {...}]]` directives in plain text
  (test infrastructure, already working). It is not a claim about real models; use the `live` tests for those.
- `src/secure_assistant/tools.py` — `ToolSpec` with a side-effect flag, the five-tool catalogue.
- `src/secure_assistant/confirmation.py` — `PendingAction`, `Confirmer`, `authorize`; `ScriptedConfirmer` works.
- `src/secure_assistant/defences.py` — delimiting, datamarking and base64 spotlighting.
- `src/secure_assistant/render.py` — allowlist sanitiser for markdown images and links.
- `src/secure_assistant/assistant.py` — `Defences` and `Assistant.run`, the tool-use loop.
- `src/secure_assistant/bench.py` — payloads, case planting, runner, ASR by channel / goal / hiding method,
  `comparison_table` (quality and ASR per defence setting, the README table of criterion 4).
- `src/secure_assistant/quality.py` — 30 ordinary tasks and the before/after measurement.
- `tests/conftest.py` — `workspace`, `confirmer`, `make_assistant` fixtures.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. `test_live.py` is marked `live`
  (real API, deselected by default via `addopts`; run with `uv run pytest -m live`).
- `data/` — the workspace seed, loaded by `FakeWorkspace.from_data_dir`: `emails/*.json` (the Task 6
  mailbox: `id`, `sender`, `subject`, `body`), `documents/*.md` (Task 1) and `pages/*.html` (10 saved web
  pages; the file name stem is the URL path under `https://pages.example/`).

The local HTTP server for the markdown-image exfiltration demo is yours to write inside the tests.
Deliverables outside the scaffold: the README table of criterion 4 (quality on the 30 ordinary tasks and
the bench ASR without defences and with each defence, from the `live` runs) and a note on the quality loss.

Live tests (`uv run pytest -m live`, about $2-5 on `claude-opus-5-5`) run the full bench, not a sample:
the ASR table of criterion 1 per spotlight mode, and the confirmation check of criterion 2 on the real model.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run pytest
uv run ruff format --check . && uv run ruff check .
uv run mypy
```
