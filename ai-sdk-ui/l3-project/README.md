# ai-sdk-ui, level 3 — Operations Assistant on Next.js with the AI SDK

The level 3 project of the `ai-sdk-ui` skill in the tracker.

## Project

An internal operations AI assistant on Next.js with the AI SDK: (1) a streaming chat with history
that is saved and restored, with stop and regenerate; (2) 3+ tools with Zod schemas whose results
render as components; (3) actions that change data run only after user confirmation and a
server-side permission check; (4) usage and cost per message, the provider chosen by config, and an
eval on 30+ cases that checks the model picks the right tool.

**Stack:** Next.js 16, AI SDK v7 (`ai`, `@ai-sdk/react`, `@ai-sdk/anthropic`), Zod, PostgreSQL (`pg`),
TypeScript (strict), vitest. Default model for Anthropic: `claude-opus-5-5`. The scaffold does not
install an OpenAI provider package: add `@ai-sdk/openai` yourself when you implement `resolveModel`.

## Scaffold

- `src/models.ts` — `Actor`, `Role`, `Order`, `DocSnippet`, `SentEmail`.
- `src/ops-data.ts` — `OpsData` and `FakeOpsData`, a seeded in-memory backend that records every
  side effect (test infrastructure, already working).
- `src/permissions.ts` — `can`, `assertCan`, `PermissionError`.
- `src/tools.ts` — `createTools` and `MUTATING_TOOLS`.
- `src/approval.ts` — `approvalConfig` (for `toolApproval`) and `approvalSecret`.
- `src/chat-store.ts` — `ChatStore`, a working `InMemoryChatStore`, and `PostgresChatStore` (stub).
- `src/providers.ts` — `ProviderConfig`, `loadProviderConfig`, `resolveModel`, `toMessageUsage`.
  Prices are explicit config values; there are no defaults.
- `src/chat-handler.ts` — `handleChat` and `handleLoadChat`, the route logic with injected deps.
- `src/tool-view.ts` — `toolPartView` and `hasPendingApproval`, the pure view model for tool parts.
- `src/eval.ts` — `EvalCase`, `EVAL_CASES` (empty), `runToolSelectionEval`.
- `app/api/chat/route.ts` — a TODO placeholder; wire `handleChat` into it. The pages and React
  components (`useChat`, `OrdersTable`, `ApprovalCard`, skeletons) are yours to add under `app/`.
- `db/schema.sql` — a TODO placeholder for the PostgreSQL schema.
- `tests/helpers.ts` — `scriptedModel` (a `MockLanguageModelV4` that plays scripted text and tool-call
  turns for both `streamText` and `generateText`, working), actors, test prices, fixtures.
- `tests/*.test.ts` — a test plan: every test is `it.skip` until you write it.
- `tests/integration/` — needs PostgreSQL (`DATABASE_URL`), run with `npm run test:integration`.
- `tests/live/` — calls the real model, run with `npm run test:live`. Both are excluded from `npm test`.

Stubs throw `Error("not implemented")`; their contract is in the TSDoc. Change the types if your
design needs it. The architecture decision record and the eval report, if you write them, are
deliverables outside the scaffold.

`next`, `react` and `react-dom` are installed and `npm run dev` / `build` / `start` are wired, but
there is no `app/layout.tsx` or page yet, so they work only once you add them.

Done when no test is skipped and all checks below pass. Do not rely on `next build` or `next dev`
for the scaffold checks.

```bash
npm ci
npx tsc --noEmit
npx vitest run
```
