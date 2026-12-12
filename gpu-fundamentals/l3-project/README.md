# gpu-fundamentals, level 3 — "Will the model fit on the GPU" calculator

The level 3 project of the `gpu-fundamentals` skill in the tracker.

## Project

A "will the model fit on the GPU" CLI calculator: (1) from a model's `config.json`, GPU specs, dtype,
context length and concurrency it outputs the memory for weights, KV cache and headroom and the
minimum tensor-parallel degree; (2) it estimates the upper bound of single-request decode speed from
memory bandwidth; (3) the memory forecast is compared with the measured
`torch.cuda.max_memory_allocated()` for two models, with the gap explained in the README; (4) unit
tests cover models with MHA and with GQA.

**Stack:** Python standard library for the calculator; `torch` and `transformers` only in the optional
`measure` extra (needed for part 3 on a CUDA GPU).

## Scaffold

- `src/gpu_fit/models.py` — `Dtype` (distinct members, `bytes_per_element` property), `ModelConfig`, `GpuSpec`, `FitRequest`,
  `FitReport`, `MeasuredRun`, `Comparison`. GPU specs have no defaults: take them from a datasheet.
- `src/gpu_fit/config.py` — `load_model_config`.
- `src/gpu_fit/memory.py` — weights, KV cache, concurrency, `min_tensor_parallel`, `build_report` (at the minimum or at a given
  tensor-parallel degree).
- `src/gpu_fit/decode.py` — `decode_tokens_per_s_upper_bound`.
- `src/gpu_fit/measure.py` — `measure_peak_memory`, `model_config_of`, `compare` (torch imported lazily).
- `src/gpu_fit/cli.py` — `format_report`, `main`.
- `tests/conftest.py` — `write_config`, `mha_config_path`, `gqa_config_path` (Llama-2-7B and
  Llama-3-8B shaped configs; already working).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Tests never touch the network or a GPU by default. The `gpu` marker (the forecast-vs-measured test)
is deselected via `addopts`; run it on a CUDA machine with `uv sync --extra measure` and
`uv run pytest -m gpu`. `uv.lock` includes the `measure` extra, but a plain `uv sync` does not install
torch, so macOS works.

Deliverable outside the scaffold: the README section with the measured-vs-forecast table for two models
and the explanation of the gap (CUDA context, activations, allocator rounding).

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
