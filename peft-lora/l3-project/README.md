# peft-lora, level 3 — QLoRA email field extractor

The level 3 project of the `peft-lora` skill in the tracker.

## Project

A model tuned with QLoRA for a narrow task (for example, extracting fields from emails into JSON):
(1) the training script with its config reproduces in one run on a 24 GB GPU, and the run with
hyperparameters and loss curves is stored in an experiment tracker; (2) a report compares the
prompted base model, the tuned model and an API model on 200+ held-out examples using the task
metric; (3) the change on a general benchmark from lm-evaluation-harness is measured and
documented; (4) the adapter is published separately from the base and runs in an inference server
as a LoRA or merged.

**Stack:** `transformers`, `peft`, `trl` (`SFTTrainer`), `bitsandbytes`, lm-evaluation-harness,
an experiment tracker of your choice (MLflow, W&B, ...), `anthropic` Messages API for the API model
(default model `claude-opus-5-5`), pydantic. Optionally Unsloth for the comparison run.

## Scaffold

- `src/qlora_extract/config.py` — `TrainConfig` (pydantic, no hyperparameter defaults), `load_config`.
- `config.example.toml` — the shape of a config file; fill in your own values.
- `src/qlora_extract/data.py` — `Example`, `load_examples`, `build_prompt`, `to_sft_record`.
- `src/qlora_extract/tracking.py` — `ExperimentTracker` Protocol and `FakeTracker` (in-memory,
  test infrastructure, already working).
- `src/qlora_extract/train.py` — `build_bnb_config`, `build_lora_config`, `estimate_trainable_params`,
  `estimate_memory_gb`, `train`, `sweep` (injected `train_fn` and per-run tracker), `main` (the
  `qlora-train` script). Heavy imports happen lazily or under `TYPE_CHECKING`.
- `src/qlora_extract/metrics.py` — the task metric: `parse_output`, `score_example`, `aggregate`.
- `src/qlora_extract/evaluate.py` — `Extractor` Protocol, `AnthropicExtractor` (API model), `HfExtractor`
  (prompted base or base + adapter), `compare_systems`, `render_report`.
- `src/qlora_extract/benchmark.py` — `BenchmarkRunner` Protocol, `LmEvalRunner`,
  `measure_regression`, `render_regression`.
- `src/qlora_extract/publish.py` — adapter validation, `publish_adapter` (adapter-only Hub repo), size
  ratio, `merge_adapter`, logit diff, `build_serve_command`.
- `tests/conftest.py` — working test infrastructure: `make_examples`, `ScriptedExtractor`,
  `ScriptedBenchmarkRunner`, `tracker`, `heldout` and `fake_adapter_dir` fixtures.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Outside the scaffold (documents): the written report of the three-way comparison and the benchmark
change, and the notes on the sweep and the memory/step-time measurements.

## Heavy dependencies

`torch`, `transformers`, `peft`, `trl`, `bitsandbytes` (Linux only), `datasets` and `huggingface-hub` are
in the optional extra `train`; `lm-eval` is in `bench`. A plain `uv sync` installs neither, so the scaffold checks run on
macOS without a GPU. The lock includes both extras. On the GPU machine: `uv sync --extra train --extra bench`.

## Markers

- `gpu` — needs a CUDA GPU (24 GB for the 7-8B QLoRA run) and the `train` extra.
- `heavy` — needs the `train` extra (builds `BitsAndBytesConfig` / `LoraConfig`) but no GPU and no download.
- `live` — calls the real Anthropic API (`ANTHROPIC_API_KEY` or `ant auth login`) or the real Hub (`HF_TOKEN`).

All three are deselected by default (`addopts = "-m 'not gpu and not heavy and not live'"`). Run
them with `uv run pytest -m gpu -o addopts=""`, `-m heavy -o addopts=""` or `-m live -o addopts=""`. No default test downloads a model or hits the network.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
