# enterprise-integration, level 3 — Enterprise Knowledge Assistant

The level 3 project of the `enterprise-integration` skill in the tracker.

## Project

An enterprise knowledge assistant integrated into a customer-like environment (Keycloak in Docker as the IdP, and Google Drive or Confluence Cloud Free as the source, as in Tasks 1–3): (1) users sign in through OIDC (authorization code with PKCE, tokens validated via JWKS) and every downstream API call runs with the user's delegated identity through RFC 8693 token exchange, not through a shared service account; (2) a connector syncs documents and ACLs incrementally (a change token, `Retry-After` on 429, nested groups expanded), and a test proves that a user never gets chunks from documents they cannot open in the source; (3) access revoked in the source disappears from answers within a target window stated in the README (for example, one sync interval), with the measurements recorded in a table `change | revoked at | gone at | window s`; (4) the model is reachable only over private networking (a Bedrock interface VPC endpoint with an IAM role, or an Azure Private Endpoint with managed identity) with keyless auth, and the README has a network diagram and a security checklist for the customer's IT team. (Paid API, ~$1; paid AWS or Azure account, ~$1–2, delete the resources afterwards.)

**Stack:** FastAPI-style service (you add the web layer), Keycloak in Docker as the IdP, PyJWT with
JWKS, `httpx2`, `anthropic` (answer model `claude-opus-5-5`, ids in `config.py`;
`anthropic[bedrock]` with `AsyncAnthropicBedrockMantle` and SigV4 from an IAM role for the private
path), pydantic.

**Cost and resources:** paid API ~$1 and a paid AWS or Azure account ~$1–2 (a Bedrock interface VPC
endpoint or an Azure Private Endpoint); delete the cloud resources afterwards. Google Drive and
Confluence Cloud Free cost nothing.

## Scaffold

- `src/enterprise_assistant/config.py` — model ids (`claude-opus-5-5` and its Bedrock id), `max_tokens` and effort.
- `src/enterprise_assistant/models.py` — `UserContext`, `Document`, `Chunk`, `DeltaPage`, `SyncReport`.
- `src/enterprise_assistant/oidc.py` — PKCE, `exchange_code`, `TokenValidator`, `JwksProvider` and
  `HttpJwksProvider`; `FakeIdp` (RSA keys, signs tokens, rotates keys behind a stale JWKS cache
  until a forced refresh, records `jwks_calls`; test infrastructure, already working).
- `src/enterprise_assistant/delegation.py` — `call_downstream_as_user`, `HttpTokenExchanger`
  (RFC 8693); `FakeExchanger` and `FakeDownstream` (per-user grants, already working).
- `src/enterprise_assistant/source.py` — `SourceClient` protocol, `DriveSourceClient` (Google Drive Changes
  API with `startPageToken`; Confluence Cloud Free is the alternative); `FakeSource` (delta tokens, paging, nested groups, `throttle_next(n)`,
  `can_open`; already working).
- `src/enterprise_assistant/acl.py` — nested group expansion, `can_see`.
- `src/enterprise_assistant/index.py` — `chunk_document`, `ChunkIndex` with ACL per chunk.
- `src/enterprise_assistant/connector.py` — `Connector.sync`, `CheckpointStore`
  (`InMemoryCheckpointStore` works).
- `src/enterprise_assistant/retrieval.py` — `Retriever`, `measure_stale_window` (returns `revoked_at`, `gone_at` and the window).
- `src/enterprise_assistant/network.py` — private-endpoint and keyless checks, `build_model_client`
  (Bedrock Mantle client on the VPC endpoint, no keys).
- `src/enterprise_assistant/assistant.py` — `authenticate`, `KnowledgeAssistant.answer`.
- `tests/conftest.py` — `idp`, `validator`, `source`, `alice`/`bob` documents, `scripted_client`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. Tests marked
  `integration` (Keycloak in Docker) or `live` (real cloud endpoint, a Google Drive folder or a Confluence space) are
  deselected by default via `addopts`.

Deliverables outside the scaffold (documents): the network diagram, the security checklist for the
customer's IT team, and the documented stale-window target and its measurement table
`change | revoked at | gone at | window s` go in this README / a `docs/` file.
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
(needs the real private endpoint or a Google Drive / Confluence Cloud Free test account).
