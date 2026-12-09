# AI Engineer Exercises

Practical work for the skill tree in [ai-engineer-learning-tracker](https://github.com/iYasya/ai-engineer-learning-tracker).
Exercises are grouped by skill, not by week: each top-level folder is a skill slug from the tracker's `skills/*.md`.

## Layout

```
<skill-slug>/
  l2-tasks/     # level 2: the skill's Tasks, one subfolder per task when it needs code
  l3-project/   # level 3: the skill's Project
```

Each code folder is a separate [uv](https://docs.astral.sh/uv/) project with its own dependencies.
A skill or level gets a folder only when there is work in it.

| Skill | Level | Folder | Topic |
| --- | --- | --- | --- |
| `python` | 3 | [`python/l3-project`](python/l3-project) | Log analyzer CLI: generators, formatter Protocol, entry point |
| `async-python` | 3 | [`async-python/l3-project`](async-python/l3-project) | Async HTTP client: concurrency limit, timeout, retry, stats |
| `testing` | 3 | [`testing/l3-project`](testing/l3-project) | Test suite for the backend-api project: mocks, PostgreSQL in a container, coverage |
| `backend-api` | 3 | [`backend-api/l3-project`](backend-api/l3-project) | Document Management API: FastAPI, auth, PostgreSQL, background processing |
| `llm-apis` | 3 | [`llm-apis/l3-project`](llm-apis/l3-project) | Chat with history on two providers: PostgreSQL history, token usage, truncation |
| `prompt-engineering` | 3 | [`prompt-engineering/l3-project`](prompt-engineering/l3-project) | Ticket triage with versioned prompts, eval set and injection tests |
| `structured-output` | 3 | [`structured-output/l3-project`](structured-output/l3-project) | AI Document Extractor: Structured Outputs, uncertainty, streaming, cost |
| `tool-calling` | 3 | [`tool-calling/l3-project`](tool-calling/l3-project) | CRM Assistant: validated, permission-checked, idempotent tool calls |
| `llm-reliability` | 3 | [`llm-reliability/l3-project`](llm-reliability/l3-project) | LLM gateway: two providers, retries, fallback, streaming, tracing |

## Working on an exercise

```bash
cd async-python/l3-project
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
