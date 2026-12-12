# mcp, level 3 — CRM MCP Server

The level 3 project of the `mcp` skill in the tracker.

## Project

A CRM MCP Server over the tool-calling project's CRM Assistant database (customers, orders, tickets; or SQLite with the same tables): (1) tools `search_customers`, `get_customer`, `get_orders`, `create_ticket` and `update_ticket` with input schemas and `outputSchema`, resources with customer information, CRM documentation and order statuses, and a `triage_ticket` prompt; (2) the server runs independently of the AI application over stdio and Streamable HTTP, connects to one MCP host (Claude Code or Claude Desktop) and is checked with your own client from Task 4, and the README says who initiates each primitive; (3) authorization via OAuth with Keycloak in Docker as the authorization server (as in Task 6; tests sign JWTs locally): a token without the required scope cannot call write tools, and a token for another audience is rejected; (4) execution errors come back as a result with `isError: true`, and no arbitrary SQL query can be run through MCP; (5) integration tests through an MCP client cover every tool, including error cases, and every call is logged with the user, tool, arguments and duration, but without tokens. (Paid API, < $0.05.)

**Stack:** official `mcp` Python SDK 2.x (`MCPServer`, `Client`, Streamable HTTP, revision 2026-07-28),
SQLite (stdlib `sqlite3`), pydantic, PyJWT, Starlette, uvicorn, `anthropic` Messages API for your own client
(model id `CLIENT_MODEL` in `config.py`, default `claude-opus-5-5`; one short tool-use loop, under $0.05).

## Scaffold

- `src/crm_mcp/config.py` — `Settings`, the scope constants and `CLIENT_MODEL` (working).
- `src/crm_mcp/models.py` — pydantic models; tool return types become the `outputSchema`s.
- `src/crm_mcp/db.py` — SQLite schema with the same tables as the CRM Assistant database from the tool-calling
  project, `CrmDb.seeded()` (working test data), `CrmDb.open(path)` (working, points at an existing
  CRM Assistant SQLite file; raises `FileNotFoundError` if the file is missing instead of creating an empty one); the parameterised query methods are stubs.
- `src/crm_mcp/auth.py` — `JwtTokenVerifier`, `auth_settings`, `require_scope`.
- `src/crm_mcp/audit.py` — `redact`, `logged_call`, `CallRecord`.
- `src/crm_mcp/server.py` — `create_server` (tools, resources, prompt), `transport_security`,
  `create_http_app`, `main` (stdio / HTTP entry point, run as `python -m crm_mcp`).
- `src/crm_mcp/client.py` — your own client: MCP tools to Anthropic tool definitions, results back,
  the tool-use loop.
- `tests/conftest.py` — `settings`, `db`, `mint_token` (signs test JWTs), `mcp_client` (in-memory
  `Client(server)`, no process, no network) — all working.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Tests that spawn the stdio server as a subprocess or bind a real HTTP port are marked `integration`,
and tests that call the real Anthropic API are marked `live`. Both are deselected by default
(`addopts`); run them with `uv run pytest -m integration` or `-m live`. OAuth tests use
`httpx2.ASGITransport` (`httpx2` is the HTTP client the `mcp` SDK uses), so they run in-process
and stay in the default run.

Keycloak is optional for the tests: `mint_token` signs JWTs locally, so the default run needs no
authorization server. For the real flow of the project (as in Task 6) run Keycloak in Docker, point
`CRM_MCP_ISSUER` at its realm and replace the shared-secret verifier with its JWKS. Nothing starts it
for you; a starting point (`26.4` is a real tag; use the one you ran in Task 6, see `docker image ls quay.io/keycloak/keycloak`):

```yaml
services:
  keycloak:
    image: quay.io/keycloak/keycloak:26.4   # or the tag from Task 6
    command: start-dev
    environment:
      KC_BOOTSTRAP_ADMIN_USERNAME: admin
      KC_BOOTSTRAP_ADMIN_PASSWORD: admin
    ports:
      - "8080:8080"
```

Deliverable outside the scaffold: a README section saying who initiates each primitive (tools: the
model; resources: the application; prompts: the user), how to connect a host (Claude Code or Claude
Desktop) and how to check the server with your own client from Task 4 (`client.py`; MCP Inspector
is an alternative).

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run pytest -m integration
uv run ruff format . && uv run ruff check .
uv run mypy
```
