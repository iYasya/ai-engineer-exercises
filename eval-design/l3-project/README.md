# eval-design, level 3 — Eval suite for a ticket classifier

The level 3 project of the `eval-design` skill in the tracker.

## Project

An eval suite for the ticket classifier from llm-apis Task 7 on Bitext customer-support tickets (or another LLM feature of yours with labelled inputs): (1) an error-analysis report over 50+ logged outputs with a taxonomy of 5+ failure modes and their frequency; (2) a versioned golden set of 150+ tagged cases (segment, difficulty, source), including Bitext tickets that are not in the prompt and 15+ hard edge cases from the error analysis; (3) a script reports every metric (exact match per label, JSON schema validity) overall and per tag with 95% bootstrap confidence intervals; (4) a comparison of two prompts or models with a paired analysis (McNemar or paired bootstrap) and a decision record (metric deltas with intervals, p-value, cases that regressed, chosen version). (Paid API, ~$1–3.)

**Stack:** `anthropic` (classifier model `claude-haiku-5-5`, a bulk role; set in `config.py`, override with
`TICKET_EVALS_MODEL`), pydantic, `jsonschema`, stdlib `random`
and `statistics` for the bootstrap, JSONL files.

## Scaffold

The feature under eval is the Bitext ticket classifier (`category` + `intent`; the Bitext
support dataset is downloaded by you, never by the tests); swap it for your own feature if you have
one, keeping the shape input / reference / tags. Source tags are `bitext`, `edge` and `synthetic`.

- `eval/golden_v1.jsonl` — the golden set: 3 example rows, grow it to 150+.
- `eval/traces.jsonl` — logged feature outputs for error analysis (raw text + parsed label or
  `null`): 3 example rows, add 50+.
- `src/ticket_evals/config.py` — the classifier model id (`claude-haiku-5-5`, env override), `effort`
  and `max_tokens`.
- `src/ticket_evals/models.py` — `GoldenCase`, `Tags`, `GoldenSet`, `Trace`, `Prediction`, `Run` and the Bitext `Category` / `Intent` values.
- `src/ticket_evals/feature.py` — the `Classifier` protocol, `AnthropicClassifier`, `run_classifier`,
  `parse_label`, `save_run` / `load_run`.
- `src/ticket_evals/dataset.py` — `load_golden_set`, `validate_golden_set`, `tag_counts`,
  `leaked_into_prompt`.
- `src/ticket_evals/error_analysis.py` — `TraceNote`, `FailureMode`, `validate_taxonomy`,
  `mode_frequencies`.
- `src/ticket_evals/metrics.py` — exact match, set F1, JSON schema validity, forbidden phrases and the
  per-case `Metric` classes built on them (category and intent exact match, schema validity).
- `src/ticket_evals/stats.py` — `bootstrap_ci`, `paired_bootstrap`, `mcnemar_exact`, `cohens_kappa`,
  `required_sample_size`.
- `src/ticket_evals/report.py` — `score_run`, `build_report`, `render_report` and the `ticket-evals`
  command.
- `src/ticket_evals/compare.py` — `compare_runs`, `render_comparison`.
- `tests/conftest.py` — `FakeClassifier` (scripted answers), `make_case`, `make_run`, and the
  `small_golden` / `golden_file` fixtures. These work already.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. `test_live.py` is
  marked `live` and deselected by default (`ANTHROPIC_API_KEY=… uv run pytest -m live`).

Deliverables outside the scaffold (documents, write them yourself): the error-analysis report with
the failure-mode taxonomy and frequencies, and the decision record for the prompt/model comparison.
The decision record lists the metric deltas with intervals, the p-value, the cases that regressed
and the chosen version. The notes and taxonomy data the report rests on go in `eval/notes.jsonl` and `eval/failure_modes.jsonl`.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
