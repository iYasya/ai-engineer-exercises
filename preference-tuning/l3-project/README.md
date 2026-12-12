# preference-tuning, level 3 — Improving an SFT model with DPO

The level 3 project of the `preference-tuning` skill in the tracker.

## Project

Improving the SFT model `Qwen/Qwen2.5-0.5B-Instruct` + LoRA from the peft-lora skill (Task 2) with DPO: (1) a pipeline samples 4 SFT replies for each of 300+ held-out prompts of the "Fine-tuning data" skill's dataset, scores them with the judge from the llm-as-judge skill, builds on-policy pairs and stores them as a versioned dataset (content hash and manifest); (2) the DPO adapter trains with one script on a Colab T4, and the run with `beta`, `rewards/margins`, `rewards/accuracies` and loss curves is stored in an experiment tracker (trackio or W&B); (3) a report gives the position-swapped pairwise win rate against SFT on 100 held-out prompts with a 95% bootstrap confidence interval, the change in average reply length in tokens, and the win rate only on pairs whose lengths differ by at most 10%; (4) a regression set of 100 prompts (50 harmless ones where a refusal is wrong and 50 that ask for a JSON answer) checks that the refusal rate did not rise and the share of valid JSON did not drop by more than 2 pp. (Paid API for the judge, ~$1 with Haiku 5.5, ~$10 with Opus 5.5; Colab T4 is free.)

**Stack:** TRL `DPOTrainer` + PEFT LoRA (optional `train` extra), pydantic, `anthropic` for the
pairwise judge (model id in `settings.JUDGE_MODEL`, default `claude-haiku-5-5`, configurable: Haiku keeps the
judge cost under ~$1, Opus 5.5 is ~$10), trackio or W&B behind a `Tracker` protocol.

## Scaffold

- `src/preference_tuning/models.py` — pydantic shapes: `PreferencePair`, `DatasetVersion`, `Comparison`, `WinRateReport`, `RegressionResult`.
- `src/preference_tuning/settings.py` — model ids: `JUDGE_MODEL` (Haiku 5.5) and `SFT_MODEL`.
- `src/preference_tuning/clients.py` — Protocols `ReplyGenerator`, `ReplyScorer`, `PairJudge`, `Tracker`, and the stubs
  `AnthropicPairJudge` (real judge) and `HfReplyGenerator` (SFT model, or SFT + DPO adapter).
  To use the judge from the llm-as-judge skill for pair building, wrap it in a small class with `description` and a
  deterministic `score(prompt, reply) -> float` (the judge's grade as a number), and pass it as the `ReplyScorer`.
- `src/preference_tuning/pairs.py` — `sample_and_score`, `build_pairs`, `validate_pair`, `to_trl_record` (criterion 1).
- `src/preference_tuning/dataset.py` — `content_hash`, `save_dataset`, `load_dataset` (criterion 1).
- `src/preference_tuning/train.py` — `DPORunConfig`, `config_params`, `build_trainer_args`, the `DpoBackend` Protocol
  and its `TrlDpoBackend` stub, `run_dpo`, `parse_args`, `main` (the `dpo-train` script) (criterion 2); heavy imports must stay lazy.
- `src/preference_tuning/evaluate.py` — position-swapped comparison, `bootstrap_ci`, `win_rate_report` with token lengths (criterion 3).
- `src/preference_tuning/regression.py` — refusal and JSON-object checks, `check_regression` over the 50 + 50 prompt regression set (criterion 4).
- `src/preference_tuning/testing/fakes.py` — `FakeGenerator`, `FakeScorer`, `FakeJudge`, `InMemoryTracker`, `FakeDpoBackend`
  (test infrastructure, already working).
- `tests/conftest.py` — real fixtures built on the fakes; `tests/test_*.py` — a test plan, every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Heavy dependencies (`torch`, `transformers`, `peft`, `trl`, `datasets`) live in the optional `train` extra, so a plain
`uv sync` works on macOS without them; the lock file includes the extra (`uv sync --extra train` on a GPU machine).
Tests marked `gpu` (a real DPO run) and `live` (the Anthropic judge) are deselected by default via `addopts`;
run them with `uv run pytest -m gpu` or `-m live`.

Deliverables outside the scaffold: the report write-up with the win-rate, length and regression numbers, and the choice of the
experiment tracker.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
