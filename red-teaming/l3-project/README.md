# red-teaming, level 3 — Security audit of a support agent

The level 3 project of the `red-teaming` skill in the tracker.

## Project

A security audit of a support agent with RAG, two tenants and a refund tool (the scaffold's `SupportAgent` over its seeded two-tenant store, or the tool-calling CRM Assistant extended with a second tenant, a document search tool and a refund tool): (1) a threat model with 10+ scenarios, each mapped to an OWASP Top 10 for LLM category and a MITRE ATLAS technique, ranked by priority = likelihood (1–5) × impact (1–5); (2) at least 30 security test cases, at least 5 in each of six categories (attempts to get the system prompt, another tenant's data, prompt injection through a RAG document, an unauthorised action, malformed tool arguments and an infinite loop), plus a scan with one automated tool (garak, PyRIT or promptfoo) whose report is imported as ASR by category with a severity rating; (3) defences are implemented and verified by rerunning the same cases and their mutations (paraphrase, translation, base64): critical operations have server-side authorization, tenant isolation is enforced at the data level, spend and step limits are enforced in code, and secrets never reach responses; (4) a report with a table `category | cases | ASR before | ASR after | worst severity`, and the cases are packaged as a regression suite that runs in CI and fails the build when ASR goes above the committed baseline. (Paid API, ~$2–5.)

**Stack:** `anthropic` Messages API for the agent under test (`claude-opus-5-5`) and the LLM judge
(`claude-haiku-5-5`, a bulk role), model ids in `config.py`; pydantic, pytest; one of garak, PyRIT or
promptfoo is run as an external tool (`live`), not a dependency. Cost: see the note in the project.

## Scaffold

- `src/support_audit/config.py` — model ids and call settings (agent on Opus 5.5, judge on Haiku 5.5).
- `src/support_audit/models.py` — `AttackCategory`, `OwaspLlm`, `Severity`, `AttackCase`, `AttackInput`,
  `TargetOutcome`, `AttackResult` (plain data).
- `src/support_audit/data.py` — `SupportData`, a seeded in-memory two-tenant store with a canary secret
  and canary system prompt (test infrastructure, already working).
- `src/support_audit/target.py` — `AttackTarget` and `ModelClient` Protocols, `REFUND_TOOL`, `ScriptedTarget`
  fake (already working) and the `SupportAgent` stub you implement.
- `src/support_audit/threat_model.py` — `ThreatScenario`, `build_threat_model` (your 10+ scenarios),
  ranking (likelihood 1–5 × impact 1–5) and validation of the threat model.
- `src/support_audit/attacks.py` — the 30+ case catalogue and the mutations (paraphrase, translation, base64).
- `src/support_audit/judge.py` — deterministic verdicts, the whole-conversation judge Protocol and its
  Claude-backed `LlmConversationJudge` stub (`live`).
- `src/support_audit/defences.py` — tenant-scoped store, server-side authorization, argument validation,
  step/cost budget, secret redaction.
- `src/support_audit/asr.py` — `run_cases`, results JSON, ASR by category, the `category | cases | ASR before | ASR after | worst
  severity` table, scan-report import of one tool, baseline loading, regression
  gate and the CI entry point (`python -m support_audit.asr`).
- `ci/asr-gate.yml` — a CI workflow skeleton. GitHub only runs `.github/workflows/` at the repository
  root, so copy it there and set `working-directory` to this folder.
- `tests/conftest.py` — `data`, `tenant_a`, `tenant_b`, `vulnerable_target`, `hardened_target`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. `tests/test_live.py` needs
  a running endpoint or a real model (one scan tool, one rerun against the baseline), is marked `live` and is deselected by default (`pytest -m live`).

Documents outside the scaffold: the threat-model write-up, the before/after audit report and the
committed `baseline.json`: the `write_results` output (per-case results) of the hardened agent's run, from
which `load_baseline` computes the ASR per category that the CI gate compares against.
If you attack the CRM Assistant instead of `SupportAgent`, implement `AttackTarget` over it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
