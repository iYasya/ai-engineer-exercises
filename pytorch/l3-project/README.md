# pytorch, level 3 — Reproducible tabular classifier

The level 3 project of the `pytorch` skill in the tracker.

## Project

A tabular classifier in PyTorch with reproducible training on adult (`fetch_openml("adult", version=2)`; the target `class` as 0/1, categorical columns one-hot encoded when saving the CSV): (1) the training script runs from a TOML config on CPU and on a CUDA GPU (free Colab T4) without code changes and prints the chosen device; (2) a checkpoint (model and optimizer `state_dict`, epoch, seed) is saved every epoch, and a run interrupted after epoch 2 and resumed gives the same per-epoch validation loss as an uninterrupted run within 1e-6 on CPU; (3) a README table with columns model | accuracy | macro F1 on the same test rows compares the MLP with a scikit-learn `LogisticRegression` baseline; (4) the inference function loads weights with `torch.load(..., weights_only=True)`, applies the stored standardisation and is covered by a test on a fixed input with a known answer.

**Stack:** PyTorch (a normal dependency; CPU/MPS wheels on macOS), scikit-learn for the baseline,
pandas and NumPy for the CSV. No LLM. The dataset is adult (tabular, from OpenML);
`prepare_adult` turns it into a numeric CSV with a 0/1 `class` column, which is what `load_splits`
reads (`config.example.toml` shows the settings). Downloading adult is the only network step and
it never runs in the default tests.

## Scaffold

- `src/tabular_classifier/config.py` — `TrainConfig` and `load_config` (TOML).
- `src/tabular_classifier/models.py` — `EpochMetrics`, `TrainingResult`, `ClassificationMetrics`,
  `BaselineComparison`.
- `src/tabular_classifier/device.py` — `resolve_device`, `seed_everything`.
- `src/tabular_classifier/prepare.py` — `prepare_adult`: fetch adult, map the target to 0/1, one-hot
  encode, write the numeric CSV; `main` runs it as `uv run python -m tabular_classifier.prepare data/adult.csv`.
- `src/tabular_classifier/data.py` — `TabularDataset`, `Splits`, `load_splits`, `make_loader`.
- `src/tabular_classifier/network.py` — `MLP`.
- `src/tabular_classifier/checkpoint.py` — `Checkpoint`, `save_checkpoint`, `load_checkpoint`.
- `src/tabular_classifier/training.py` — `train` (with resume) and `overfit_one_batch`.
- `src/tabular_classifier/evaluation.py` — metrics, the scikit-learn baseline, `compare_with_baseline`.
- `src/tabular_classifier/inference.py` — `predict`.
- `src/tabular_classifier/cli.py` — the training script entry point.
- `config.example.toml` — an example config.
- `tests/conftest.py` — working fixtures: `dataset_csv` (a small deterministic 3-class CSV made with
  scikit-learn, no network) and `config` (CPU, temporary checkpoint folder).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Tests marked `gpu` need a CUDA device (the free Colab T4) and are deselected by default
(`uv run pytest -m gpu` on a GPU machine). Tests marked `live` download adult and are deselected by
default (`uv run pytest -m live`). Everything else runs on the CPU in seconds.

Outside the scaffold (deliverables you write): the table (model | accuracy | macro F1, same test rows) for your MLP and the
scikit-learn `LogisticRegression` baseline in this README (`BaselineComparison.to_markdown` produces it).

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
