# enterprise-integration, level 3 — Enterprise Knowledge Assistant

The level 3 project of the `enterprise-integration` skill in the tracker.

## Project

An enterprise knowledge assistant integrated into a customer-like environment: (1) users sign in
through an OIDC IdP and every downstream API call runs with the user's delegated identity, not through
a shared service account; (2) a connector syncs documents and ACLs incrementally from at least one
enterprise source, and a test proves that a user never gets chunks from documents they cannot open in
the source; (3) access revoked in the source disappears from answers within a documented, measured
window; (4) the model is reachable only over private networking with keyless auth, and the README has a
network diagram and a security checklist for the customer's IT team.

**Stack:** FastAPI-style service (you add the web layer), PyJWT with JWKS, `httpx`, `anthropic`
(default model `claude-opus-5-5`; `anthropic[bedrock]` with `AsyncAnthropicBedrockMantle` and
SigV4 from an IAM role for the private path), pydantic.

## Scaffold

- `src/enterprise_assistant/models.py` — `UserContext`, `Document`, `Chunk`, `DeltaPage`, `SyncReport`.
- `src/enterprise_assistant/oidc.py` — PKCE, `exchange_code`, `TokenValidator`, `JwksProvider` and
  `HttpJwksProvider`; `FakeIdp` (RSA keys, signs tokens, rotates keys behind a stale JWKS cache
  until a forced refresh, records `jwks_calls`; test infrastructure, already working).
- `src/enterprise_assistant/delegation.py` — `call_downstream_as_user`, `HttpTokenExchanger`
  (RFC 8693); `FakeExchanger` and `FakeDownstream` (per-user grants, already working).
- `src/enterprise_assistant/source.py` — `SourceClient` protocol, `GraphSourceClient` (SharePoint via
  Microsoft Graph); `FakeSource` (delta tokens, paging, nested groups, `throttle_next(n)`,
  `can_open`; already working).
- `src/enterprise_assistant/acl.py` — nested group expansion, `can_see`.
- `src/enterprise_assistant/index.py` — `chunk_document`, `ChunkIndex` with ACL per chunk.
- `src/enterprise_assistant/connector.py` — `Connector.sync`, `CheckpointStore`
  (`InMemoryCheckpointStore` works).
- `src/enterprise_assistant/retrieval.py` — `Retriever`, `measure_stale_window`.
- `src/enterprise_assistant/network.py` — private-endpoint and keyless checks, `build_model_client`
  (Bedrock Mantle client on the VPC endpoint, no keys).
- `src/enterprise_assistant/assistant.py` — `authenticate`, `KnowledgeAssistant.answer`.
- `tests/conftest.py` — `idp`, `validator`, `source`, `alice`/`bob` documents, `scripted_client`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. Tests marked
  `integration` (Keycloak in Docker) or `live` (real cloud endpoint, SharePoint tenant) are
  deselected by default via `addopts`.

Deliverables outside the scaffold (documents): the network diagram, the security checklist for the
customer's IT team, and the documented stale-window measurement go in this README / a `docs/` file.
The web layer (login redirect, callback, session) and the real Keycloak/Bedrock wiring are yours.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest                      # integration and live are deselected by default
```

Opt-in runs: `uv run pytest -m integration` (needs Keycloak in Docker) and `uv run pytest -m live`
(needs the real private endpoint or a SharePoint test tenant).
