# quantization, level 3 — Quantization study

The level 3 project of the `quantization` skill in the tracker.

## Project

A quantization study for `Qwen/Qwen2.5-7B-Instruct` on 4-class `ag_news` classification: (1) at
least three variants (bf16, int8 W8A8 or FP8, int4 W4A16 via GPTQ or AWQ with LLM Compressor on
256–512 `ag_news` train samples) run with the same vLLM config on one rented L4; (2) a table
`variant, weights GB, max concurrency, output tokens/s, p50 latency` for each variant; (3) accuracy
on 200+ `ag_news` test items balanced across the 4 classes, broken down by class, and WikiText-2
perplexity; (4) a recommendation of the fastest variant that loses at most 2 pp of accuracy in every
class against bf16, and the study reproduces with two commands, one that builds the checkpoints and
one for the tables and the recommendation. (Rented GPU, ~$5–10 in total.)

**Stack:** vLLM, LLM Compressor (GPTQ or AWQ), bitsandbytes or FP8 checkpoints, pydantic. The heavy
packages live in the optional `gpu` extra (`uv sync --extra gpu`, Linux + CUDA GPU); the default
`uv sync` and the test run need neither a GPU nor any download.

## Scaffold

- `src/quant_study/models.py` — plan, variant, serving config and result dataclasses (plain data).
- `src/quant_study/backend.py` — `ServingBackend` Protocol (the vLLM boundary) and `FakeBackend`, a
  deterministic in-memory backend with per-variant fidelity, memory and latency; records starts,
  stops, scoring windows and load-test concurrency and can fail a variant's load test (test infrastructure, already working).
- `src/quant_study/plan.py` — `load_plan`, `validate_plan`.
- `src/quant_study/performance.py` — `parse_startup_log`, `percentile`, `summarize`, `measure_all`.
- `src/quant_study/quality.py` — `load_examples`, `is_correct`, `perplexity`, `evaluate`, `evaluate_all`.
- `src/quant_study/report.py` — `render_markdown`, `recommend`.
- `src/quant_study/quantize.py` — `select_calibration`, `quantize_variant` (LLM Compressor, lazy import),
  `main` (`quant-study-quantize`: produces the int8/FP8/int4 checkpoints).
- `src/quant_study/cli.py` — `run_study`, `make_vllm_backend` (lazy vLLM import), `main` (`quant-study`).
- `tests/conftest.py` — `plan`, `examples` (240 synthetic, four `ag_news` classes as segments) and `backend` fixtures.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. `gpu`-marked tests need the
  `gpu` extra, a CUDA GPU and weights and are deselected by default (`uv run pytest -m gpu`).

Deliverables outside the scaffold: the 200+ `ag_news` test items as JSONL, the calibration data and the
written recommendation. The study reproduces with two commands: `quant-study-quantize` (checkpoints) and
`quant-study` (tables and recommendation).

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
