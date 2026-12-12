# prompt-engineering, level 3 — Ticket triage with versioned prompts

The level 3 project of the `prompt-engineering` skill in the tracker.

## Project

A ticket classification and summarisation service with versioned prompts: (1) prompts are stored as versioned template files, the active version is chosen by config, and every call logs the prompt version; (2) an eval set of 30+ Bitext tickets labelled with their `category` (extending the 20 from Task 1) and a script that runs two prompt versions on it and prints a table `version | accuracy | format_errors`, where each answer returns the category in `<category>` and a one-sentence summary in `<summary>`; (3) ticket content is isolated with tags, and 10+ injection tickets keep their correct category on the active prompt. (Paid API, < $0.5.)

**Stack:** `anthropic`, pydantic, `string.Template`, `tomllib`. Model: the classifier is a bulk role, so
it defaults to `claude-haiku-5-5` (set in `config.py` or `TRIAGE_MODEL`, never inline). Haiku 5.5
thinks adaptively and its default effort is `medium`: the scaffold sends `output_config={"effort":
"low"}` with `max_tokens=4000`, no `temperature`, and a `max_tokens` stop is reported as a format
error, not parsed as a short answer.

## Scaffold

- `prompts/<name>/<version>.md` — prompt templates (`triage/v1.md`, `summarize/v1.md` are placeholders to write; you also write a second version of each).
- `prompts.toml` — the active version of each prompt.
- `eval/dataset.jsonl` — the labelled set: 3 example rows (`id`, `text`, `category`), add Bitext
  tickets until it has 30+ (your 20 from Task 1 plus at least 10 more). Bitext has only `instruction`
  (the ticket text) and `category`, so there is no subject and no priority.
- `eval/injections.jsonl` — injection tickets with the category they must keep: 2 examples, add 8+
  more (10+ in total).
- `src/ticket_triage/config.py` — model id, `max_tokens` and effort constants.
- `src/ticket_triage/models.py` — `Ticket`, `LabelledTicket`, `TriageResult`, the 5 categories
  (the 5 Bitext categories you picked in llm-apis Task 7, UPPERCASE as in the dataset; replace the
  defaults if yours differ).
- `src/ticket_triage/prompts.py` — `PromptRegistry`, `isolate`, `render`.
- `src/ticket_triage/llm.py` — the `LLM` protocol and `AnthropicLLM`.
- `src/ticket_triage/service.py` — `TriageService`, `parse_triage`, `parse_summary` (one sentence).
- `src/ticket_triage/compare.py` — `load_dataset`, `evaluate`, `main` (the `triage-compare` command).
- `tests/conftest.py` — `FakeLLM`, `registry`, `eval_dir`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped, `uv run pytest -m live` passes against the real model, `uv run triage-compare v1 v2` prints the
`version | accuracy | format_errors` table on 30+ examples, and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
ANTHROPIC_API_KEY=… uv run triage-compare v1 v2
ANTHROPIC_API_KEY=… uv run pytest -m live
```
