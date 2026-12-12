import type { FakeBackendOptions } from "../src/lib/fake-backend.js";

export interface FakeBackendServer {
  /** Base URL to use as `BACKEND_URL` for the Next.js app under test, e.g. `http://127.0.0.1:8100`. */
  url: string;
  close(): Promise<void>;
}

/**
 * The "mocked model" of the E2E run: a `FakeBackend` served over HTTP (`node:http`), so Playwright's
 * `webServer` can start the Next.js app with `BACKEND_URL` pointing here instead of FastAPI and a real LLM.
 *
 * - Routes mirror `openapi/openapi.json`; each reads `Authorization: Bearer`, `traceparent` and
 *   `Idempotency-Key` into the `BackendCallContext` it passes to the `FakeBackend`.
 * - `/chat/stream` pipes the fake's SSE body to the response and aborts it when the client disconnects.
 * - `BackendError` becomes its status code; `port` 0 (the default) picks a free port.
 */
export function startFakeBackendServer(
  _options: FakeBackendOptions & { port?: number } = {},
): Promise<FakeBackendServer> {
  throw new Error("not implemented");
}
