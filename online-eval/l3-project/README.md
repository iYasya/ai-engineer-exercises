# online-eval, level 3 — Online evaluation loop

The level 3 project of the `online-eval` skill in the tracker.

## Project

An online evaluation loop for the eval-design ticket classifier behind a FastAPI endpoint (as in Task 2), on simulated traffic: a script replays Bitext tickets as requests from synthetic users over 14+ days and generates explicit and implicit feedback (thumbs down, regeneration, escalation) more often when the answer does not match the Bitext label: (1) every answer is logged in PostgreSQL with a trace id, versions and variant, and the feedback is linked to it; (2) a daily job samples traces (random, with negative feedback and with a triggered guardrail) into a review queue and runs an LLM judge calibrated on 50+ of your labels, as in llm-as-judge, and a dashboard (a SQL view or a notebook chart) shows the daily pass rate per prompt version; (3) an A/B test of two prompts is run with a pre-registered plan (primary and guardrail metrics, randomisation unit, sample size from a power analysis), an SRM check and a written conclusion with the difference in negative-feedback rate and its 95% confidence interval; (4) reviewed failures are exported into the eval-design offline golden set with a new dataset version. (Paid API, ~$1–3 with a cheap model such as Haiku 5.5 for the classifier and the judge.)

**Stack:** FastAPI, PostgreSQL (`psycopg` 3), `anthropic` async SDK (`claude-haiku-5-5` for the classifier and the judge, both bulk
roles; set in `config.py`, override with `CLASSIFIER_MODEL` / `JUDGE_MODEL`), pydantic, `scipy` (chi-square), `asyncio`. The feature under evaluation is the `eval-design` Bitext
ticket classifier behind a FastAPI endpoint, on simulated traffic; swap it if you evaluate another
feature.

## Scaffold

- `src/online_eval/config.py` — classifier and judge model ids (`claude-haiku-5-5`, env overrides),
  `effort`, `max_tokens`.
- `src/online_eval/api.py` — `create_app`: the classifier behind FastAPI (`POST /classify` logs the
  answer before replying, `POST /feedback`, `GET /health/live`) and its request/response models.
- `src/online_eval/simulate.py` — `simulate_traffic`: Bitext tickets replayed as synthetic users over
  14+ days (`MIN_DAYS`; fewer raises `ValueError`), feedback that depends on whether the answer matches the label.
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
- `tests/conftest.py` — working test infrastructure: `make_trace` factory, `seeded_store`
  (in-memory, 20 traces), scripted `FakeJudge` (failing and broken trace ids).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your
design needs it.

Deselected by default (see `addopts`):

- `integration` — needs a real PostgreSQL: `DATABASE_URL=postgresql://... uv run pytest -m integration`.
- `live` — calls the real Anthropic API: `ANTHROPIC_API_KEY=... uv run pytest -m live`.

Deliverables outside the scaffold (documents): the pre-registered A/B test plan (primary metric,
guardrails, randomisation unit, power analysis of about 3,200 users per arm for 8% -> 10%, duration), the written A/B conclusion (difference in negative-feedback rate with its 95% confidence
interval), and the dashboard (a notebook or a plain SQL view over the same tables).

Done when no test is skipped and all checks below pass.

```bash
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
