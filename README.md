# AI Engineer Exercises

Practical tasks for weeks 1–14 of the 16-week AI engineer roadmap.
Each week is a separate [uv](https://docs.astral.sh/uv/) project with its own dependencies.

| Week | Project | Topic |
| --- | --- | --- |
| 1 | [`week01-async-http-client`](week01-async-http-client) | Async HTTP client: concurrency limit, timeout, retry, stats |

## Working on a week

```bash
cd week01-async-http-client
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
