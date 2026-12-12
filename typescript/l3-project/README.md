# typescript, level 3 — Typed LLM backend client

The level 3 project of the `typescript` skill in the tracker.

## Project

A typed TypeScript client for an LLM Q&A backend with `POST /v1/ask` (a JSON answer with citations) and `POST /v1/ask/stream` (SSE events `text-delta`, `citation`, `error`, `finish`), described by the FastAPI OpenAPI schema `openapi/openapi.json` (the Task 5 FastAPI app extended with these two endpoints, or the sample schema in the scaffold): (1) types are generated from the schema with `openapi-typescript`, and responses are also validated with Zod at runtime; (2) streaming answers over SSE are exposed as an async iterator with cancellation through an `AbortSignal`; (3) a per-request timeout and retry with exponential backoff on 429 and 5xx that honours `Retry-After`, with errors modelled as a discriminated union; (4) a package with a strict `tsconfig`, ESLint and Vitest in CI, and CI fails when the generated types drift from the schema.

**Stack:** TypeScript 5 (strict, `noUncheckedIndexedAccess`), Zod 4, `openapi-typescript`, Vitest, ESLint.
npm is used because pnpm is not installed here; the scripts work the same under pnpm.

## Scaffold

- `openapi/openapi.json` — a small sample of the backend schema (`/v1/ask`, `/v1/ask/stream`). Replace it
  with the real export of your FastAPI app (`app.openapi()`); a real backend is the Task 5 FastAPI app
  with these two endpoints added.
- `src/generated/schema.d.ts` — output of `npm run gen:types` (already generated, committed).
- `src/errors.ts` — `ClientError` discriminated union, `Result`, `ClientException`, `describeError`,
  `isRetryable`.
- `src/schemas.ts` — generated-type aliases, Zod schema declarations to implement, `parseWith`.
- `src/sse.ts` — `SseParser` and `readSse` (events split across chunks).
- `src/retry.ts` — `backoffDelayMs`, `withRetry`.
- `src/client.ts` — `KnowledgeAssistantClient.ask` and `.streamAnswer`.
- `src/testing/fake-backend.ts` — `fakeBackend`, a deterministic fake `fetch` (JSON, SSE chunks, network
  error, hang; it records each request's `signal` and whether an SSE body was cancelled), plus
  `sseEvents` and `splitEvery` (test infrastructure, already working).
- `tests/helpers.ts` — `makeClient` (fake backend, no real sleeping), `validAnswer`.
- `tests/*.test.ts` — a test plan: every test is `it.skip` until you write it.
- `tests/live.live.test.ts` — needs a running backend; excluded unless `LIVE=1`.
- `ci/ci.yml` — skeleton workflow including the drift check. GitHub only runs the repo-root
  `.github/workflows/`; to wire it, copy it there and set `working-directory: typescript/l3-project`.
- `npm run check:drift` — regenerates the types into a temp file and diffs against the committed ones.

Stubs `throw new Error("not implemented")`; their contract is in the TSDoc. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
npm ci
npx tsc --noEmit
npm run lint
npx vitest run           # live tests are excluded; LIVE=1 npx vitest run includes them
npm run check:drift
```
