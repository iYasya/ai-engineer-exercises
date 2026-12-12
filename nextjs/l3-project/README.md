# nextjs, level 3 — Document management app

The level 3 project of the `nextjs` skill in the tracker.

## Project

A document management web app on Next.js: (1) list, upload and view pages where Server Components
read from PostgreSQL and slow blocks stream through Suspense; (2) mutations only through Server
Actions with Zod validation and revalidation; (3) authentication and access to one's own documents
only, checked in every action and Route Handler and covered by tests; (4) secrets only on the
server, a Docker image with `standalone`, and a Playwright E2E test of the key flow in CI.

**Stack:** Next.js 16 (App Router), React 19, TypeScript (strict), Zod, `pg`, Vitest, Playwright.

## Scaffold

- `src/server/` — the logic, framework-free so it is testable with Vitest:
  - `documents.ts` — `DocumentRecord`, `uploadInputSchema`, `ActionResult`, `parseUploadForm`.
  - `auth.ts` — `Session`, `GetSession`, `getSessionFromCookies` (the real session source), `requireSession`,
    error classes.
  - `repository.ts` — `DocumentRepository` and `InMemoryDocumentRepository` (test fake, already working).
  - `storage.ts` — `FileStorage`, `InMemoryFileStorage` (test fake, already working) and
    `LocalDiskFileStorage` (the production adapter, stub; `tests/storage.test.ts`).
  - `service.ts` — use cases (`listDocuments`, `uploadDocument`, ...) over an injected `Deps`.
  - `postgres.ts`, `env.ts`, `container.ts` — the PostgreSQL repository, env validation, production wiring.
- `src/app/` — layout, `documents` pages with `loading.tsx` / `error.tsx`, the Server Actions file and
  the file-download Route Handler (thin wrappers over `service.ts`).
- `db/schema.sql`, `Dockerfile`, `.dockerignore`, `next.config.ts` — skeletons with TODO comments.
- `e2e/documents.spec.ts`, `playwright.config.ts` — Playwright skeleton (skipped tests).
- `.github/workflows/ci.yml` — CI skeleton. GitHub only runs the repo root `.github/workflows`, so to wire it
  copy it there and set `working-directory: nextjs/l3-project` plus a path filter.
- `tests/helpers.ts` — `makeDeps(session)` and `uploadForm(...)` (working). `tests/*.test.ts` — a test plan:
  every test is `it.skip` until you write it.
- `stubs/server-only.ts` — Vitest aliases `server-only` to it, because the real package throws outside a
  React server build.

Stubs throw `Error("not implemented")`; their contract is in the TSDoc. Change the types if your design needs it.
`npm run dev` / `npm run build` / `npm start` are wired but not run as part of the scaffold checks.

Integration tests (`tests/*.integration.test.ts`, need PostgreSQL via `DATABASE_URL`) are excluded from `npm test`;
run them with `npm run test:integration`. E2E runs with `npm run test:e2e` (needs a built app), in CI only.

Done when no test is skipped and all checks below pass.

```bash
npm ci
npx tsc --noEmit
npx vitest run
```
