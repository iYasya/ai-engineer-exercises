# online-eval, level 3 — Online evaluation loop

The level 3 project of the `online-eval` skill in the tracker.

## Project

An online evaluation loop for a deployed LLM feature: (1) every answer is logged in PostgreSQL
with a trace id, versions and variant, and explicit and implicit feedback are linked to it;
(2) a daily job samples traces (random and with negative feedback) into a review queue and runs
the calibrated judge on them, and a dashboard shows the pass rate per version; (3) an A/B test of
two prompts is run with pre-registered metrics, an SRM check and a written conclusion with
confidence intervals; (4) reviewed production failures are exported into the offline golden set
with a new dataset version.

**Stack:** PostgreSQL (`psycopg` 3), `anthropic` async SDK (default model `claude-opus-5-5`),
pydantic, `scipy` (chi-square), `asyncio`. The feature under evaluation is a support-ticket
classifier, the same domain as `eval-design`; swap it if you evaluate another feature.

## Scaffold

- `src/online_eval/models.py` — `TraceRecord`, `FeedbackEvent` / `FeedbackKind` (explicit and
  implicit), `Variant`, `ReviewItem`, `JudgeVerdict`, `DailyPassRate`.
- `src/online_eval/store.py` — the `TraceStore` protocol and a working `InMemoryTraceStore` fake.
- `src/online_eval/postgres.py` — `PostgresTraceStore` and the daily negative-share report.
- `sql/schema.sql`, `sql/negative_share.sql` — skeletons with TODO comments (the DDL and the query).
- `src/online_eval/feedback.py` — `log_answer`, `record_feedback`, `feedback_coverage`.
- `src/online_eval/sampling.py` — `build_review_queue`.
- `src/online_eval/judge.py` — the `Judge` protocol, `AnthropicJudge`, `run_judge_job`,
  `daily_pass_rates`, `pass_rate_alerts`.
- `src/online_eval/experiment.py` — `assign_variant`, `check_srm`, `required_sample_size`,
  `compare_proportions`.
- `src/online_eval/golden.py` — `ReviewedFailure`, `next_version`, `export_failures`.
- `src/online_eval/trajectories.py` — agent trajectory checks on production runs.
- `tests/conftest.py` — working test infrastructure: `make_trace` factory, `seeded_store`
  (in-memory, 20 traces), scripted `FakeJudge` (failing and broken trace ids).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your
design needs it.

Deselected by default (see `addopts`):

- `integration` — needs a real PostgreSQL: `DATABASE_URL=postgresql://... uv run pytest -m integration`.
- `live` — calls the real Anthropic API: `ANTHROPIC_API_KEY=... uv run pytest -m live`.

Deliverables outside the scaffold (documents): the pre-registered A/B test plan (primary metric,
guardrails, randomisation unit, power analysis, duration), the written A/B conclusion with
confidence intervals, and the dashboard (a notebook or a plain SQL view over the same tables).

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
