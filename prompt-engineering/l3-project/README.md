# prompt-engineering, level 3 — Ticket triage with versioned prompts

The level 3 project of the `prompt-engineering` skill in the tracker.

## Project

A ticket classification and summarisation service with versioned prompts: (1) prompts are stored as
versioned templates and the active version is chosen by config; (2) there is an eval set of 30+ labelled
examples and a script that compares two prompt versions; (3) ticket content is isolated with tags, and a
set of injection tests does not change the classifier's behaviour.

**Stack:** `anthropic` (default model `claude-opus-5-5`), pydantic, `string.Template`, `tomllib`.

## Scaffold

- `prompts/<name>/<version>.md` — prompt templates (`triage/v1.md`, `summarize/v1.md` are placeholders to write).
- `prompts.toml` — the active version of each prompt.
- `eval/dataset.jsonl` — the labelled set: 3 example rows, add at least 27 more.
- `eval/injections.jsonl` — injection attempts with the label they must keep: 2 examples, add more.
- `src/ticket_triage/models.py` — `Ticket`, `LabelledTicket`, `TriageResult`, categories and priorities.
- `src/ticket_triage/prompts.py` — `PromptRegistry`, `isolate`, `render`.
- `src/ticket_triage/llm.py` — the `LLM` protocol and `AnthropicLLM`.
- `src/ticket_triage/service.py` — `TriageService`, `parse_triage`, `parse_summary`.
- `src/ticket_triage/compare.py` — `load_dataset`, `evaluate`, `main` (the `triage-compare` command).
- `tests/conftest.py` — `FakeLLM`, `registry`, `eval_dir`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped, `uv run pytest -m live` passes against the real model, `uv run triage-compare v1 v2` prints both
reports on 30+ examples, and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
ANTHROPIC_API_KEY=… uv run triage-compare v1 v2
ANTHROPIC_API_KEY=… uv run pytest -m live
```
