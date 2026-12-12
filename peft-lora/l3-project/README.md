# peft-lora, level 3 — QLoRA ticket field extractor

The level 3 project of the `peft-lora` skill in the tracker.

## Project

A model tuned with QLoRA from `Qwen/Qwen2.5-7B-Instruct` (as in Task 3) for a narrow task: turning a Bitext customer-support ticket into JSON `{category, intent, order_number, …}`, where the ticket's `{{…}}` placeholders are filled with Faker values that become the gold fields (data built with the fine-tuning-data pipeline, 2,000+ train and 200+ held-out examples): (1) the training script with its config runs in one go on a rented 24 GB GPU, a rerun with the same seed gives a final val loss within 2% of the first, and the run with hyperparameters and loss curves is stored in an experiment tracker; (2) a report table (system, exact match, field F1) compares the prompted base model, the tuned model and an API model on the 200+ held-out examples; (3) a table (task, base, tuned, delta) shows the change on `ifeval` or `mmlu` from lm-evaluation-harness (`--limit 200`); (4) the adapter is published to the Hub separately from the base and is served by vLLM as a LoRA or merged. (Rented GPU 24 GB, ~$2–4; Paid API, ~$1–2.)

**Stack:** `transformers`, `peft`, `trl` (`SFTTrainer`), `bitsandbytes`, lm-evaluation-harness,
an experiment tracker of your choice (MLflow, W&B, ...), vLLM as the inference server
(`vllm serve --enable-lora --lora-modules`), `faker` for the placeholder values, `anthropic` Messages
API for the API model (id in `config.API_MODEL`, `claude-opus-5-5`: the quality system of the
comparison), pydantic. Optionally Unsloth for the comparison run.

## Scaffold

- `src/qlora_extract/config.py` — `TrainConfig` (pydantic, no hyperparameter defaults), `API_MODEL`, `load_config`.
- `config.example.toml` — the shape of a config file; fill in your own values.
- `src/qlora_extract/data.py` — `Example`, `build_examples_from_bitext` (Faker-filled placeholders as gold fields),
  `load_examples`, `build_prompt`, `to_sft_record`.
- `src/qlora_extract/tracking.py` — `ExperimentTracker` Protocol and `FakeTracker` (in-memory,
  test infrastructure, already working).
- `src/qlora_extract/train.py` — `build_bnb_config`, `build_lora_config`, `estimate_trainable_params`,
  `train`, `main` (the `qlora-train` script). Heavy imports happen lazily or under `TYPE_CHECKING`.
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

Outside the scaffold (documents): the written report of the three-way comparison table and the
benchmark-change table.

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
