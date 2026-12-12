# llm-as-judge, level 3 — Calibrated judge

The level 3 project of the `llm-as-judge` skill in the tracker.

## Project

A calibrated judge for a real quality criterion: (1) 150+ human labels with a written labelling
guideline, split into few-shot, dev and test; (2) the judge returns validated structured output with
a critique and a verdict, and the judge prompt and model version are stored with every grade; (3) TPR
and TNR on test meet a stated threshold (for example, 0.85) and are reported with confidence
intervals; (4) a bias report: the share of verdicts that flip when the order changes and the
sensitivity to length, with mitigations applied.

**Stack:** `anthropic` SDK (default model `claude-opus-5-5`), pydantic, plain Python statistics
(bootstrap) — no numpy needed.

## Scaffold

- `src/calibrated_judge/models.py` — `LabeledExample`, `Split`, `Verdict` (`{critique, pass}`),
  `PairVerdict` (`{critique, winner}`),
  `Grade` (verdict + prompt version + model + usage), `PairGrade`.
- `src/calibrated_judge/labels.py` — `load_labels`, stratified deterministic `split_labels`, leak check.
- `src/calibrated_judge/client.py` — the `JudgeClient` protocol (text reply constrained by a JSON
  Schema) and `AnthropicJudgeClient` (stub, live only).
- `src/calibrated_judge/judge.py` — `JudgePrompt` and `PairwisePrompt` (versioned), `parse_verdict`,
  `parse_pair_verdict`, `Judge`, `PairwiseJudge`.
- `src/calibrated_judge/metrics.py` — confusion matrix, TPR, TNR, bootstrap intervals.
- `src/calibrated_judge/calibration.py` — `calibrate` on the test split, `CalibrationReport`,
  `corrected_pass_rate`.
- `src/calibrated_judge/bias.py` — position flip rate, length sensitivity, filler padding, and the
  before/after-mitigation report.
- `src/calibrated_judge/store.py` — append/read grades as JSONL.
- `tests/conftest.py` — working test infrastructure: `ScriptedJudgeClient`, `RuleJudgeClient` and
  `PairRuleJudgeClient` (deterministic pointwise / pairwise judges from a rule, for building biased
  judges), `NoisyJudgeClient` (errs at known FNR/FPR) and `make_labels` (seeded synthetic labels).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.
- `data/` — put your `labels.jsonl` here (the real labels are yours to make).

Deliverables outside the scaffold: the labelling guideline (a document), the final calibration and
bias report.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.
Tests never call a model. Tests marked `live` need `ANTHROPIC_API_KEY` and are deselected by default
(`uv run pytest -m live` runs them).

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
