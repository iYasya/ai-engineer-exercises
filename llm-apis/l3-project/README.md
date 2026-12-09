# llm-apis, level 3 — Chat with history on two providers

The level 3 project of the `llm-apis` skill in the tracker.

## Project

A "chat with history" CLI or HTTP service on top of two providers: (1) conversation history is stored
in PostgreSQL and restored by `conversation_id`; (2) the provider is picked by config without changing
calling code; (3) token usage of every request is written to the DB; (4) a response truncated by the
limit is flagged explicitly.

**Stack:** `anthropic` and `openai` async SDKs, SQLAlchemy 2 async + asyncpg, pydantic-settings.
Default Anthropic model: `claude-opus-5-5`; set `CHAT_OPENAI_MODEL` yourself.

## Scaffold

- `src/chat_service/models.py` — provider-neutral `ChatMessage`, `TokenUsage`, `ProviderReply`, `ChatTurn`.
- `src/chat_service/providers/base.py` — the `ChatProvider` protocol.
- `src/chat_service/providers/anthropic_provider.py`, `openai_provider.py` — the two adapters.
- `src/chat_service/providers/__init__.py` — `build_provider(settings)`.
- `src/chat_service/store.py` — tables and `ConversationStore`.
- `src/chat_service/service.py` — `ChatService.send`.
- `src/chat_service/cli.py` — `main`, wired as the `chat` command.
- `.env.example`, `docker-compose.yml` — configuration and a local PostgreSQL.
- `tests/conftest.py` — `FakeProvider`, `make_reply` and a SQLite `sessionmaker`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.
Create the tables with `Base.metadata.create_all` or add Alembic.

Done when no test is skipped, a conversation survives a restart of `uv run chat --conversation <id>` on
both providers, and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
docker compose up -d && cp .env.example .env && uv run chat
```
