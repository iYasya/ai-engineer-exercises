# pytorch, level 3 — Reproducible tabular classifier

The level 3 project of the `pytorch` skill in the tracker.

## Project

A classifier (tabular or text) in PyTorch with reproducible training: (1) the training script runs
from a config on CPU and GPU without code changes; (2) a checkpoint is saved every epoch, and a
resumed run gives the same metrics within tolerance; (3) test-set metrics are compared with a
scikit-learn baseline in the README; (4) the inference function loads weights with
`weights_only=True` and is covered by a test on a fixed input.

**Stack:** PyTorch (a normal dependency; CPU/MPS wheels on macOS), scikit-learn for the baseline,
pandas and NumPy for the CSV. No LLM and no network. This scaffold takes the tabular option; the
dataset is yours (any numeric CSV with an integer class column; `config.example.toml` shows the
settings).

## Scaffold

- `src/tabular_classifier/config.py` — `TrainConfig` and `load_config` (TOML).
- `src/tabular_classifier/models.py` — `EpochMetrics`, `TrainingResult`, `ClassificationMetrics`,
  `BaselineComparison`.
- `src/tabular_classifier/device.py` — `resolve_device`, `seed_everything`.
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

Tests marked `gpu` need a CUDA device and are deselected by default (`uv run pytest -m gpu` on a GPU
machine). Everything else runs on the CPU in seconds.

Outside the scaffold (deliverables you write): the table of test-set metrics for your model and the
scikit-learn baseline in this README (`BaselineComparison.to_markdown` produces it).

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
