# hf-transformers, level 3 — Ticket classifier on a fine-tuned encoder

The level 3 project of the `hf-transformers` skill in the tracker.

## Project

A ticket classifier built on a fine-tuned encoder model (DistilBERT or ModernBERT) for the `category` label (11 classes) of the Bitext customer-support dataset, trained on MPS or a free Colab T4: (1) a `Trainer` training script with a YAML config reproduces test macro F1 within 1 percentage point when re-run with the same seed; (2) the dataset split and the model are versioned in private Hub repositories (a free HF account), and inference loads the model at a pinned commit `revision`; (3) a FastAPI endpoint does batch inference with padding and returns the label with its probability; (4) the model card holds test-split metrics, a description of the data and known limitations.

**Stack:** `transformers` (`Trainer`, `AutoModelForSequenceClassification`), `datasets`, a small
encoder such as DistilBERT or ModernBERT, FastAPI, pydantic, PyYAML. The data is Bitext customer-support (CDLA-Sharing-1.0, so
re-publishing a split is allowed): text column `instruction`, label column `category`. Training runs on
MPS or a free Colab T4.

## Scaffold

- `src/ticket_classifier/config.py` — `TrainConfig` (pinned revisions, seed, hyperparameters), `load_config` (YAML).
- `src/ticket_classifier/models.py` — `Ticket`, `SplitMetrics`, `TrainResult`, `Prediction`, `ModelCardData`.
- `src/ticket_classifier/data.py` — `load_tickets`, `tokenize_batch`, `keep_short_enough`.
- `src/ticket_classifier/metrics.py` — `macro_f1`, `compute_metrics` for `Trainer`.
- `src/ticket_classifier/train.py` — `build_training_arguments`, `train`, `main`, seeding, `reproducibility_gap`; `main` is the
  `train-ticket-classifier` script (`uv run --extra ml train-ticket-classifier --config run.yaml`).
- `src/ticket_classifier/hub.py` — `HubClient` Protocol, the `HfHubClient` stub (real Hub) and `FakeHub`,
  an in-memory Hub with commit hashes that records `(repo_id, commit, private)` per push (test
  infrastructure, already working).
- `src/ticket_classifier/publish.py` — `render_model_card`, `publish_run`.
- `src/ticket_classifier/inference.py` — `SequenceClassifier` Protocol, the `HfSequenceClassifier` stub (real
  model + tokenizer), `TicketClassifier` (`from_hub`, `predict`).
- `src/ticket_classifier/api.py` — request/response models and `create_app`; `tests/test_api.py` drives it with
  `httpx2.AsyncClient` + `httpx2.ASGITransport` (dev group; Starlette's `TestClient` would need `httpx`).
- `tests/conftest.py` — working fixtures: `KeywordBackend` (a deterministic fake classifier), `backend`,
  `hub`, `config`, `model_dir`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Heavy dependencies (`torch`, `transformers`, `datasets`, `accelerate`, `huggingface-hub`) live in the
optional extra `ml`, so `uv sync` works without them (the stubs use Protocols and never import them).
Install them with `uv sync --extra ml` when you implement; import them lazily inside functions. The
lock file includes the extra.
Tests marked `heavy` (need the extra, real training) and `live` (real Hub, network) are deselected by
default: run them with `uv run pytest -m heavy` / `-m live`.

Outside the scaffold (deliverables you write): the YAML config file for your run and the published
model card itself (rendered by `render_model_card`).

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
