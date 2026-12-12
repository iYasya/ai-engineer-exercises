# fine-tuning-data, level 3 — SFT Dataset Pipeline

The level 3 project of the `fine-tuning-data` skill in the tracker.

## Project

A pipeline that prepares an SFT dataset from raw support logs: (1) one command builds a versioned
conversational dataset and publishes it to a private Hub repository with a dataset card; (2) a report
shows the example count before and after every filter (deduplication, length, PII, quality); (3) an
automated test checks that the test split overlaps train neither by customer nor by 13-grams; (4) a
script prints a rendered example with its loss mask, showing that only assistant tokens plus EOS are
counted.

**Stack:** `datasketch`, `pydantic`; optional `hf` extra with `transformers`, `trl`, `huggingface-hub`.

## Scaffold

- `src/sft_pipeline/models.py` — `Message`, `RawLog`, `Dialogue`, `validate_messages`, `logs_to_dialogues`.
- `src/sft_pipeline/filters.py` — `FilterStep` and the filter factories (dedup, near dedup, length,
  PII, quality, decontamination), `ngrams`.
- `src/sft_pipeline/report.py` — `run_filters`, `FilterReport`, `render_report`.
- `src/sft_pipeline/split.py` — `split_by_customer` and the overlap helpers.
- `src/sft_pipeline/masking.py` — `ChatTokenizer` Protocol, `render`, `build_labels`, `render_masked`.
- `src/sft_pipeline/hub.py` — `write_dataset`, `render_dataset_card`, `publish` (one commit on `main` tagged
  with the version), the `HubClient` Protocol, the `HfDatasetHub` stub (real Hub) and `FakeHub` (an
  in-memory Hub with commits and tags, test infrastructure, already working).
- `src/sft_pipeline/cli.py` — `BuildConfig` (paths, split fractions, filter thresholds), `build`, `show_example`,
  `main` (the `sft-pipeline` entry point).
- `src/sft_pipeline/testing/fake_tokenizer.py` — `FakeTokenizer`, a deterministic ChatML-like tokenizer
  (test infrastructure, already working; no downloads).
- `tests/conftest.py` — `tokenizer`, `hub`, `raw_logs`, `dialogues` fixtures.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Heavy dependencies (`transformers`, `trl`, `huggingface-hub`) live in the optional `hf` extra, so
plain `uv sync` works without them. Import them lazily (inside functions, or under `TYPE_CHECKING`);
install with `uv sync --extra hf`. The lock file includes the extra.

Markers, deselected by default (`addopts`): `heavy` needs the `hf` extra and a real tokenizer download
(run `uv run pytest -m heavy`); `live` publishes to a real private Hub repo and needs `HF_TOKEN`.

Outside the scaffold: the manual review of 100 examples and the dataset-card prose are yours.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
