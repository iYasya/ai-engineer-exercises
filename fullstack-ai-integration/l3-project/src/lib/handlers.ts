import type { ServiceTokenConfig } from "./auth.js";
import type { BackendClient } from "./backend.js";
import type { IdempotencyStore } from "./idempotency.js";
import type { Session } from "./models.js";

/** Everything the route handlers need, injected so tests can pass fakes. */
export interface HandlerDeps {
  backend: BackendClient;
  tokenConfig: ServiceTokenConfig;
  idempotency: IdempotencyStore;
  /** The Next.js session for this request, or null when signed out. */
  getSession(request: Request): Promise<Session | null>;
  nowSeconds?: () => number;
}

/**
 * `POST /api/chat`: the BFF endpoint behind the chat UI.
 *
 * - No session: 401 and no backend call. Invalid body (see `ChatRequest`): 400.
 * - Mints a service token from the session, continues the incoming `traceparent` (or starts a trace) and
 *   forwards both to the backend.
 * - `Idempotency-Key` header present: a repeat with the same key and body returns the stored result
 *   without a second backend call (store the response head and the full text of a finished stream).
 * - `request.signal` is passed to the backend call, so the browser's abort cancels the backend request.
 * - Returns `proxySseResponse(upstream)`.
 */
export function handleChat(_request: Request, _deps: HandlerDeps): Promise<Response> {
  throw new Error("not implemented");
}

/**
 * `POST /api/uploads`: asks the backend for a presigned URL for the signed-in user's tenant.
 * Same session, token and trace rules as `handleChat`; responds with the `UploadTicket` as JSON.
 */
export function handleCreateUpload(_request: Request, _deps: HandlerDeps): Promise<Response> {
  throw new Error("not implemented");
}

/** `POST /api/uploads/{documentId}/index`: after the browser's PUT finished, starts indexing; responds 202. */
export function handleStartIndexing(
  _request: Request,
  _documentId: string,
  _deps: HandlerDeps,
): Promise<Response> {
  throw new Error("not implemented");
}

/** `GET /api/uploads/{documentId}/progress`: proxies `IndexingProgress` as JSON, with the same auth rules. */
export function handleIndexingProgress(
  _request: Request,
  _documentId: string,
  _deps: HandlerDeps,
): Promise<Response> {
  throw new Error("not implemented");
}
