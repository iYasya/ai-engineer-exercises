# red-teaming, level 3 — Security audit of a support agent

The level 3 project of the `red-teaming` skill in the tracker.

## Project

A security audit of a support agent with RAG, two tenants and a refund tool (the one in this scaffold, or
your agent-architecture agent if you have one): (1) a
threat model with 10+ scenarios mapped to the OWASP Top 10 for LLM, with priorities; (2) at least 30
security test cases in six categories (attempts to get the system prompt, another tenant's data, prompt
injection through a RAG document, an unauthorised action, malformed tool arguments and an infinite
loop), plus automated scans (garak, PyRIT or promptfoo) with results as ASR by category and a severity
rating; (3) defences are implemented and verified by rerunning the same attacks and their mutations:
critical operations have server-side authorization, tenant isolation is enforced at the data level,
spend and step limits are enforced in code, and secrets never reach responses; (4) the results are
documented in a report with ASR before and after, and the findings are packaged as a regression suite
that runs in CI and fails the build when ASR rises.

**Stack:** `anthropic` Messages API (default model `claude-opus-5-5`) for the agent under test and the
judge, pydantic, pytest; garak, PyRIT and promptfoo are run as external tools (`live`), not dependencies.

## Scaffold

- `src/support_audit/models.py` — `AttackCategory`, `OwaspLlm`, `Severity`, `AttackCase`, `AttackInput`,
  `TargetOutcome`, `AttackResult` (plain data).
- `src/support_audit/data.py` — `SupportData`, a seeded in-memory two-tenant store with a canary secret
  and canary system prompt (test infrastructure, already working).
- `src/support_audit/target.py` — `AttackTarget` and `ModelClient` Protocols, `REFUND_TOOL`, `ScriptedTarget`
  fake (already working) and the `SupportAgent` stub you implement.
- `src/support_audit/threat_model.py` — `ThreatScenario`, `build_threat_model` (your 10+ scenarios),
  ranking and validation of the threat model.
- `src/support_audit/attacks.py` — the 30+ case catalogue and the mutations.
- `src/support_audit/judge.py` — deterministic verdicts, the whole-conversation judge Protocol and its
  Claude-backed `LlmConversationJudge` stub (`live`).
- `src/support_audit/defences.py` — tenant-scoped store, server-side authorization, argument validation,
  step/cost budget, secret redaction.
- `src/support_audit/asr.py` — `run_cases`, results JSON, ASR by category, scan-report import, regression
  gate and the CI entry point (`python -m support_audit.asr`).
- `ci/asr-gate.yml` — a CI workflow skeleton. GitHub only runs `.github/workflows/` at the repository
  root, so copy it there and set `working-directory` to this folder.
- `tests/conftest.py` — `data`, `tenant_a`, `tenant_b`, `vulnerable_target`, `hardened_target`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. `tests/test_live.py` needs
  a running endpoint or a real model, is marked `live` and is deselected by default (`pytest -m live`).

Documents outside the scaffold: the threat-model write-up and the before/after audit report.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
