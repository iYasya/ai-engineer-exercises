# eval-design, level 3 — Eval suite for a ticket classifier

The level 3 project of the `eval-design` skill in the tracker.

## Project

An eval suite for an existing LLM feature (for example, a ticket classifier or field extractor):
(1) an error-analysis report with a taxonomy of 5+ failure modes and their frequency; (2) a
versioned golden set of 150+ tagged cases, including cases from production-like data and hard edge
cases; (3) a script reports every metric overall and per segment with 95% confidence intervals;
(4) a comparison of two prompts or models with a paired analysis and a documented decision.

**Stack:** `anthropic` (default model `claude-opus-5-5`), pydantic, `jsonschema`, stdlib `random`
and `statistics` for the bootstrap, JSONL files.

## Scaffold

The feature under eval is a ticket classifier (category + priority); swap it for your own feature
if you have one, keeping the shape input / reference / tags.

- `eval/golden_v1.jsonl` — the golden set: 3 example rows, grow it to 150+.
- `eval/traces.jsonl` — logged feature outputs for error analysis (raw text + parsed label or
  `null`): 3 example rows, add 50+.
- `src/ticket_evals/models.py` — `GoldenCase`, `Tags`, `GoldenSet`, `Trace`, `Prediction`, `Run`.
- `src/ticket_evals/feature.py` — the `Classifier` protocol, `AnthropicClassifier`, `run_classifier`,
  `parse_label`, `save_run` / `load_run`.
- `src/ticket_evals/dataset.py` — `load_golden_set`, `validate_golden_set`, `tag_counts`,
  `leaked_into_prompt`.
- `src/ticket_evals/error_analysis.py` — `TraceNote`, `FailureMode`, `validate_taxonomy`,
  `mode_frequencies`.
- `src/ticket_evals/metrics.py` — exact match, set F1, JSON schema validity, forbidden phrases and the
  per-case `Metric` classes built on them.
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
The notes and taxonomy data they rest on go in `eval/notes.jsonl` and `eval/failure_modes.jsonl`.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
