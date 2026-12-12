# synthetic-data, level 3 — Synthetic support dataset

The level 3 project of the `synthetic-data` skill in the tracker.

## Project

A synthetic dataset generator for the eval and fine-tuning of a support assistant, based on the Bitext customer-support dataset: (1) the generation config (dimensions such as category × persona × complexity, seeds taken from Bitext, model, prompt versions) is versioned, and every one of 1,000+ generated questions with its `category` label carries provenance metadata; (2) the pipeline deduplicates and filters examples with an LLM judge whose TPR and TNR against 50+ hand labels are ≥ 0.8, and reports the pass rate of every filter; (3) 100 random examples are reviewed by hand with the acceptance rate recorded, and the set does not overlap a held-out set of 500 real Bitext questions; (4) a table compares the held-out macro F1 of one simple classifier (for example TF-IDF + logistic regression) trained on 200 real examples versus 200 real plus the synthetic ones, over 3+ seeds with 95% bootstrap intervals. (Paid API, ~$2–5 with a cheap model such as Haiku 5.5 for generation and the judge.)

**Stack:** `anthropic` SDK, pydantic, plain Python; scikit-learn only in the optional `downstream` extra.
The generation and judge model comes from the config (`GenerationConfig`, default `claude-haiku-5-5` for
these bulk calls; `claude-opus-5-5` would cost about $20+ for the same run). No `temperature` is sent.

## Scaffold

- `src/support_synth/models.py` — `Dimensions`, `Provenance`, `Example` (with its `category` label; `source` is `synthetic` with a `Provenance`, or `bitext` for a real row with none), `JudgeVerdict`, `FilterStat`.
- `src/support_synth/config.py` — frozen `GenerationConfig`, `config_hash`, `load_config`.
- `src/support_synth/client.py` — the `LLMClient` protocol and `AnthropicClient` (stub, live only).
- `src/support_synth/generate.py` — grid cells, the per-seed plan, `Generator`.
- `src/support_synth/dedup.py` — normalisation, n-gram Jaccard, dedupe, held-out overlap and the leakage guard.
- `src/support_synth/judge_filter.py` — `SupportJudge`, verdict parsing, calibration (TPR/TNR, `meets` defaults 0.8/0.8, 50+ labels).
- `src/support_synth/pipeline.py` — `run_pipeline` (refuses an uncalibrated judge) and `PipelineReport` (pass rate per stage).
- `src/support_synth/review.py` — the review sample and the acceptance rate.
- `src/support_synth/compare.py` — `DownstreamTask` protocol, `bootstrap_ci`, `compare` against the baseline.
- `src/support_synth/downstream.py` — `TfidfLogRegTask`, a `DownstreamTask` stub (macro F1 on the held-out set; extra `downstream`: `uv sync --extra downstream`).
- `src/support_synth/store.py` — JSONL read/write.
- `tests/conftest.py` — working test infrastructure: `ScriptedClient`, `RuleClient` (rule-based fake
  judge), `FakeDownstream` (a task with a known true effect), `make_example`, a `config` fixture.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.
- `data/` — its README lists what goes here: the Bitext seeds, the 500 held-out real questions, the 50+ calibration labels and the review log.

Deliverables outside the scaffold: the seed selection and labelling notes, the review write-up
(acceptance rate and what the rejected examples had in common) and the final comparison table.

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
