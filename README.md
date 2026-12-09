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
| `async-python` | 3 | [`async-python/l3-project`](async-python/l3-project) | Async HTTP client: concurrency limit, timeout, retry, stats |

## Working on an exercise

```bash
cd async-python/l3-project
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
