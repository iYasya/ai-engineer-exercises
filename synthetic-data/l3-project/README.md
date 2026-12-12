# synthetic-data, level 3 — Synthetic support dataset

The level 3 project of the `synthetic-data` skill in the tracker.

## Project

A synthetic dataset generator for the eval and fine-tuning of a support assistant: (1) the generation
config (dimensions, seeds, model, prompt versions) is versioned, and every example carries provenance
metadata; (2) the pipeline deduplicates and filters examples with a calibrated judge and reports the
pass rate of every filter; (3) 100 random examples are reviewed by hand with the acceptance rate
recorded, and the set does not overlap the held-out real-data set; (4) a comparison shows the effect
of the synthetic data on a downstream metric against a real-data-only baseline.

**Stack:** `anthropic` SDK (default model `claude-opus-5-5`), pydantic, plain Python (no numpy needed).

## Scaffold

- `src/support_synth/models.py` — `Dimensions`, `Provenance`, `Example`, `JudgeVerdict`, `FilterStat`.
- `src/support_synth/config.py` — frozen `GenerationConfig`, `config_hash`, `load_config`.
- `src/support_synth/client.py` — the `LLMClient` protocol and `AnthropicClient` (stub, live only).
- `src/support_synth/generate.py` — grid cells, the per-seed plan, `Generator`.
- `src/support_synth/dedup.py` — normalisation, n-gram Jaccard, dedupe, held-out overlap and the leakage guard.
- `src/support_synth/judge_filter.py` — `SupportJudge`, verdict parsing, calibration (TPR/TNR).
- `src/support_synth/pipeline.py` — `run_pipeline` (refuses an uncalibrated judge) and `PipelineReport` (pass rate per stage).
- `src/support_synth/review.py` — the review sample and the acceptance rate.
- `src/support_synth/compare.py` — `DownstreamTask` protocol, `bootstrap_ci`, `compare` against the baseline.
- `src/support_synth/store.py` — JSONL read/write.
- `tests/conftest.py` — working test infrastructure: `ScriptedClient`, `RuleClient` (rule-based fake
  judge), `FakeDownstream` (a task with a known true effect), `make_example`, a `config` fixture.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.
- `data/` — put your hand-written seeds, labelled calibration set, held-out real questions and review log here.

Deliverables outside the scaffold: the written seed set and labelling notes, the review write-up
(acceptance rate and what the rejected examples had in common), the downstream task itself and the
final comparison report.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.
Tests never call a model. Tests marked `live` need `ANTHROPIC_API_KEY` and are deselected by default
(`uv run pytest -m live` runs them).

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
