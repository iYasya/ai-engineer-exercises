# fullstack-ai-integration, level 3 — Enterprise Knowledge Assistant (web side)

The level 3 project of the `fullstack-ai-integration` skill in the tracker.

## Project

A full-stack Enterprise Knowledge Assistant: (1) a Next.js frontend and a FastAPI backend in Docker Compose
behind a reverse proxy, with streaming working end to end without buffering; (2) a typed contract from
OpenAPI with a drift check in CI; (3) service-to-service authentication with tenant isolation covered by
tests, and uploads through presigned URLs with indexing progress; (4) cancellation and idempotency of
repeated requests, one trace across all services, and Playwright E2E tests in CI with a mocked model.

**Stack:** Next.js 16 (Route Handlers as the BFF), TypeScript, `jose` for the service JWT,
`openapi-typescript`, vitest, Playwright. The FastAPI backend is your `backend-api` project; this scaffold
covers the TypeScript side and talks to the backend through a `BackendClient` interface.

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
