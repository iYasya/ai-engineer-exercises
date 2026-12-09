# python, level 3 — Log analyzer CLI

The level 3 project of the `python` skill in the tracker.

## Project

A log analyzer CLI: streams a multi-GB file through generators, outputs stats as JSON and CSV through
a shared formatter `Protocol`, runs as a command via an entry point in `pyproject.toml`, and passes
`mypy --strict` and `ruff check`.

Line format: `<ISO-8601 timestamp> <LEVEL> <source>: <message>`, for example
`2026-12-09T10:00:01+00:00 ERROR db: connection lost`.

## Scaffold

- `src/log_analyzer/models.py` — `LogRecord` and `LogStats` (frozen, slotted dataclasses), `LogLevel`.
- `src/log_analyzer/parser.py` — `parse_line` and the `read_records` generator.
- `src/log_analyzer/stats.py` — `collect`, a single-pass aggregation.
- `src/log_analyzer/formatters.py` — the `Formatter` protocol, `JsonFormatter`, `CsvFormatter`.
- `src/log_analyzer/cli.py` — `main`, wired as the `log-analyzer` command.
- `tests/conftest.py` — `write_log(lines)` and `sample_log` fixtures.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped, `uv run log-analyzer big.log --format csv` streams a multi-GB file with flat
memory, and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
uv run log-analyzer path/to/app.log --format json
```
