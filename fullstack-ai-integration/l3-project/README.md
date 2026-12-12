# fullstack-ai-integration, level 3 — Enterprise Knowledge Assistant (web side)

The level 3 project of the `fullstack-ai-integration` skill in the tracker.

## Project

A full-stack Enterprise Knowledge Assistant over arXiv PDFs uploaded by users of two tenants, built on the Document Management API from the backend-api skill and a Next.js frontend: (1) Next.js, FastAPI, PostgreSQL, MinIO and nginx in one Docker Compose, with SSE streaming from FastAPI through the Next.js Route Handler and nginx arriving gradually, not in one piece, which an integration test checks; (2) TypeScript types generated from the FastAPI OpenAPI schema with `openapi-typescript`, and CI fails on drift; (3) a short-lived JWT with user, tenant and audience from Next.js to FastAPI, with tests on both sides that a request without a token or for another tenant's document is rejected, and PDF upload straight to MinIO through a presigned URL with indexing progress up to 100%; (4) "Stop" cancels the request down to the model call, a repeated request with the same `Idempotency-Key` runs once, one trace id goes from the browser through Next.js and FastAPI to the model call, and Playwright E2E tests in CI run against a fake model backend. (Paid API, < $0.1.)

**Stack:** Next.js 16 (Route Handlers as the BFF), TypeScript, `jose` for the service JWT,
`openapi-typescript`, vitest, Playwright. The FastAPI backend is your `backend-api` project; this scaffold
covers the TypeScript side and talks to the backend through a `BackendClient` interface.
The FastAPI changes the `backend-api` project needs are: JWT verification with tenant and audience, `POST /uploads`
returning a presigned PUT to MinIO, the indexing job with `status`/`progress`, stopping the model call on client
disconnect, and `traceparent` extraction.

## Scaffold

- `src/lib/models.ts` — wire types re-exported from the generated schema, plus `Session`, `ServiceClaims`,
  `TraceContext`, `SseEvent`.
- `src/lib/backend.ts` — `BackendClient` interface, `BackendCallContext`, `BackendError`, `HttpBackendClient` stub.
- `src/lib/fake-backend.ts` — `FakeBackend`: deterministic in-memory backend with scripted SSE tokens, cancel
  counting, call recording, stepwise indexing progress, `BackendError` 401/404 like the real client, and
  per-tenant documents from the token's `tenant` claim (test infrastructure, already working).
- `src/lib/auth.ts` — `signServiceToken`, `verifyServiceToken`, `assertSameTenant`, `AuthError`.
- `src/lib/sse.ts` — `SSE_HEADERS`, `proxySseResponse`, `parseSse`.
- `src/lib/tracing.ts` — W3C `traceparent` helpers.
- `src/lib/idempotency.ts` — `IdempotencyStore`, `InMemoryIdempotencyStore`, `runIdempotent`.
- `src/lib/handlers.ts` — `handleChat`, `handleCreateUpload`, `handleStartIndexing`, `handleIndexingProgress`.
- `src/lib/client.ts` — browser side: `streamChat`, `uploadToStorage`, `watchIndexing`.
- `src/app/api/chat/route.ts` — thin Next.js Route Handler stub; wire it to `handleChat`.
- `openapi/openapi.json` + `src/generated/schema.d.ts` — a small contract and its generated types
  (`npm run gen:types`; `npm run check:drift` fails when they differ).
- `ci/ci.yml` — CI skeleton. GitHub only runs root `.github/workflows`; copy it there and set
  `defaults.run.working-directory: fullstack-ai-integration/l3-project`.
- `deploy/docker-compose.yml`, `deploy/nginx.conf` — skeletons with TODOs (not started by any check).
- `tests/helpers.ts` — `makeDeps`, sessions, token config, `jsonRequest`.
- `tests/*.test.ts` — a test plan: every test is `it.skip` until you write it.
- `tests/stack.integration.test.ts` — needs the Compose stack; excluded unless `INTEGRATION=1`.
- `e2e/chat.spec.ts`, `playwright.config.ts` — Playwright plan (skipped; not part of `npm test`).
  `e2e/fake-backend-server.ts` — `startFakeBackendServer` (stub): `FakeBackend` over HTTP as the mocked model.
  Browsers are not installed by the checks; run `npx playwright install chromium` when you get there.

Deliverable outside this scaffold: pytest tests in the `backend-api` project for the FastAPI side (no token gives
401, another tenant's document gives 404, a client disconnect stops the model call).

Stubs throw `Error("not implemented")`; their contract is in the TSDoc. Change the types if your design needs it.
`next`, `react` and `react-dom` are installed and `npm run dev` / `build` / `start` are wired, but the scaffold
has no pages or UI yet: the frontend (chat page, upload widget, routes for the upload handlers) is yours to add
under `src/app/`. `next build` may adjust `tsconfig.json` the first time it runs.

Done when no test is skipped and all checks below pass.

```bash
npm ci
npx tsc --noEmit
npx vitest run
npm run check:drift
```
