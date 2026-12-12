# llm-release-management, level 3 — Release process for an LLM feature

The level 3 project of the `llm-release-management` skill in the tracker. The feature is a
ticket-reply drafter on Bitext customer-support tickets (the same domain as `eval-design`), but this project is standalone.

## Project

A release process for a reply drafter on Bitext customer-support tickets: (1) prompts and model configs are versioned release bundles (`bundles/*.yaml`: prompt version, pinned model, parameters, tool schema version) in a registry, and a PR that changes a bundle passes an eval gate in CI on 50+ labelled tickets; (2) one command (`releasectl`) rolls out a new bundle through shadow and a 5/25/100 canary with sticky assignment by a hash of `user_id`; (3) automated analysis on 200+ requests per side rolls back without a code deploy when the canary is worse than the baseline by more than +2 pp errors, +20% p95 latency, +10% cost or −5 pp online-judge pass rate; (4) rolling back to the previous bundle takes under a minute, shown in a drill with a broken prompt, and a release log records who changed what and when. (Paid API, ~$5 with Opus 5.5.)

**Stack:** `anthropic` SDK (the drafter defaults to `claude-opus-5-5`, thinking counts toward `max_tokens`, `effort` instead of `temperature`; the online judge, a bulk role, defaults to `claude-haiku-5-5`; both ids live in `models.py`),
OpenFeature Python SDK with its in-memory (local) provider, pydantic, PyYAML (bundle files), `asyncio`; the registry is
in memory first, then PostgreSQL via `psycopg`.

## Scaffold

- `src/llm_release/models.py` — `PromptVersion`, `ModelParams`, `ModelPrice`, `ReleaseBundle`,
  `Request`, `Completion`, `CallRecord`, `ReleaseEvent`.
- `src/llm_release/registry.py` — `compute_bundle_id`, the `Registry` protocol, `InMemoryRegistry`,
  `PostgresRegistry`, `CachedRegistryClient` (TTL cache, last-known fallback).
- `src/llm_release/gate.py` — the PR eval gate: `BundleSpec`, `load_bundle_spec` (`bundles/*.yaml`),
  `evaluate_gate`, `EvalRunner`, `LlmEvalRunner`, `load_cases` (the gate needs at least 50 cases), `changed_bundle_files`.
- `src/llm_release/serving.py` — `LLMClient`, `AnthropicLLMClient`, `FeatureService`,
  `estimate_cost_usd` (price table is an input).
- `src/llm_release/shadow.py` — `ShadowRunner`, `ShadowBudget`, `ShadowStore`.
- `src/llm_release/rollout.py` — `bucket`, `build_flags` (OpenFeature `InMemoryProvider`), `Rollout`
  (`reload` picks up a state written by `releasectl` in another process).
- `src/llm_release/analysis.py` — `window_stats`, `decide` (the four thresholds and a 200-sample minimum are the documented defaults), `OnlineJudge`, `AnthropicJudge`,
  `CanaryController`.
- `src/llm_release/releaselog.py` — append-only `JsonlReleaseLog`, `who_changed`.
- `src/llm_release/releasectl.py` — the one release command (`uv run releasectl gate|rollout|advance|rollback|status`), with a
  `ReleaseContext` for tests and `JsonRolloutStateStore` for the live rollout state.
- `tests/conftest.py` — working test infra: `ScriptedLLM` (replies per bundle id, or an error),
  `ManualClock`, `ListSink`, `ListShadowStore`, `make_bundle`, `make_record`, `seeded_window`
  (deterministic baseline and canary records, with knobs for a broken canary).
- `tests/test_*.py` — a test plan: every test is skipped until you write it. `test_drill.py` is the
  end-to-end broken-prompt drill with fakes.
- Markers: `integration` (a real PostgreSQL registry) and `live` (real Anthropic calls) are
  deselected by default via `addopts`; run them with `uv run pytest -m integration` / `-m live`.

Outside the scaffold: the CI workflow that runs the eval gate on a PR touching `bundles/*.yaml`
(GitHub only runs root `.github/workflows`, so wire it there with `working-directory:
llm-release-management/l3-project` and `uv run releasectl gate <file>` per changed bundle file), and the drill write-up.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your
design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv lock --check
uv sync
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
