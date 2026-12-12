# preference-tuning, level 3 — Improving an SFT model with DPO

The level 3 project of the `preference-tuning` skill in the tracker.

## Project

Improving an SFT model with preference tuning: (1) a pipeline collects on-policy pairs from the SFT
model's replies and stores them as a versioned dataset; (2) the DPO adapter trains with one script,
and the run with `beta`, reward metrics and curves is stored in an experiment tracker; (3) a report
gives the pairwise win rate against SFT with a bootstrap confidence interval and the change in
average reply length; (4) a regression set checks that the refusal rate and format validity did not
get worse.

**Stack:** TRL `DPOTrainer` + PEFT LoRA (optional `train` extra), pydantic, `anthropic` for the
pairwise judge (default model `claude-opus-5-5`), any experiment tracker behind a `Tracker` protocol.

## Scaffold

- `src/preference_tuning/models.py` — pydantic shapes: `PreferencePair`, `DatasetVersion`, `Comparison`, `WinRateReport`, `RegressionResult`.
- `src/preference_tuning/clients.py` — Protocols `ReplyGenerator`, `ReplyScorer`, `PairJudge`, `Tracker`, and the stubs
  `AnthropicPairJudge` (real judge) and `HfReplyGenerator` (SFT model, or SFT + DPO adapter).
- `src/preference_tuning/pairs.py` — `sample_and_score`, `build_pairs`, `validate_pair`, `to_trl_record` (criterion 1).
- `src/preference_tuning/dataset.py` — `content_hash`, `save_dataset`, `load_dataset` (criterion 1).
- `src/preference_tuning/train.py` — `DPORunConfig`, `config_params`, `build_trainer_args`, the `DpoBackend` Protocol
  and its `TrlDpoBackend` stub, `run_dpo`, `parse_args`, `main` (the `dpo-train` script) (criterion 2); heavy imports must stay lazy.
- `src/preference_tuning/evaluate.py` — position-swapped comparison, `bootstrap_ci`, `win_rate_report` (criterion 3).
- `src/preference_tuning/regression.py` — refusal and format checks, `check_regression` (criterion 4).
- `src/preference_tuning/testing/fakes.py` — `FakeGenerator`, `FakeScorer`, `FakeJudge`, `InMemoryTracker`, `FakeDpoBackend`
  (test infrastructure, already working).
- `tests/conftest.py` — real fixtures built on the fakes; `tests/test_*.py` — a test plan, every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Heavy dependencies (`torch`, `transformers`, `peft`, `trl`, `datasets`) live in the optional `train` extra, so a plain
`uv sync` works on macOS without them; the lock file includes the extra (`uv sync --extra train` on a GPU machine).
Tests marked `gpu` (a real DPO run) and `live` (the Anthropic judge) are deselected by default via `addopts`;
run them with `uv run pytest -m gpu` or `-m live`.

Deliverables outside the scaffold: the report write-up with the beta comparison, and the choice of the
experiment tracker.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
