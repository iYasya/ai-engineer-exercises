import type { ChatRequest, IndexingProgress, UploadRequest, UploadTicket } from "./models.js";

/** What the BFF attaches to every call to the backend. */
export interface BackendCallContext {
  /** The signed service token, sent as `Authorization: Bearer <token>`. */
  token: string;
  /** W3C `traceparent` header value. */
  traceparent: string;
  /** Forwarded as `Idempotency-Key` when present. */
  idempotencyKey?: string;
  /** Aborting it must abort the request to the backend. */
  signal?: AbortSignal;
}

/** The FastAPI backend as the BFF sees it. Real implementation: `HttpBackendClient`; tests: `FakeBackend`. */
export interface BackendClient {
  /** Resolves with the backend's SSE response without reading its body. */
  streamChat(request: ChatRequest, ctx: BackendCallContext): Promise<Response>;
  createUpload(request: UploadRequest, ctx: BackendCallContext): Promise<UploadTicket>;
  /** Tells the backend the file is in storage; indexing starts asynchronously. */
  startIndexing(documentId: string, ctx: BackendCallContext): Promise<void>;
  getIndexingProgress(documentId: string, ctx: BackendCallContext): Promise<IndexingProgress>;
}

/** Thrown by `HttpBackendClient` when the backend answers with a non-2xx status. */
export class BackendError extends Error {
  constructor(
    readonly status: number,
    message: string,
  ) {
    super(message);
    this.name = "BackendError";
  }
}

/**
 * `fetch`-based `BackendClient`.
 *
 * - Every call sends `Authorization`, `traceparent` and (when set) `Idempotency-Key`, and passes
 *   `ctx.signal` to `fetch`.
 * - `streamChat` returns the `Response` as is (status checked, body untouched); non-2xx becomes `BackendError`.
 * - JSON calls throw `BackendError` on non-2xx.
 */
export class HttpBackendClient implements BackendClient {
  constructor(
    readonly baseUrl: string,
    readonly fetchImpl: typeof fetch = fetch,
  ) {}

  streamChat(_request: ChatRequest, _ctx: BackendCallContext): Promise<Response> {
    throw new Error("not implemented");
  }

  createUpload(_request: UploadRequest, _ctx: BackendCallContext): Promise<UploadTicket> {
    throw new Error("not implemented");
  }

  startIndexing(_documentId: string, _ctx: BackendCallContext): Promise<void> {
    throw new Error("not implemented");
  }

  getIndexingProgress(_documentId: string, _ctx: BackendCallContext): Promise<IndexingProgress> {
    throw new Error("not implemented");
  }
}
