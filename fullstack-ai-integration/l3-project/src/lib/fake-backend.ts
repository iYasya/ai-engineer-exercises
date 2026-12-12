import { decodeJwt } from "jose";
import { BackendError, type BackendCallContext, type BackendClient } from "./backend.js";
import type { ChatRequest, IndexingProgress, UploadRequest, UploadTicket } from "./models.js";

export interface FakeBackendOptions {
  /** Tokens the model "streams", one SSE `token` event each. */
  tokens?: readonly string[];
  /** Pause before each token, so tests can observe gradual delivery. */
  tokenDelayMs?: number;
  /** Polls needed to go from `queued` to `done`. */
  indexingPolls?: number;
}

export interface RecordedCall {
  method: "streamChat" | "createUpload" | "startIndexing" | "getIndexingProgress";
  ctx: BackendCallContext;
  /** Request body or document id. */
  arg: unknown;
}

/**
 * Deterministic in-memory backend (test infrastructure, already working).
 *
 * - Rejects a call whose `ctx.token` is empty with a 401 (`Response` for `streamChat`, `BackendError`
 *   otherwise, like `HttpBackendClient`). Like `fetch`, an already-aborted `ctx.signal` rejects at once.
 * - `streamChat` streams `event: token` / `data: {"text": ...}` frames, then `event: done`. It counts a
 *   stream cancelled before it finished (reader cancel or `ctx.signal` abort) in `cancelledStreams`;
 *   an abort after the last frame is not a cancellation.
 * - `calls` records every call with its context, so tests can assert headers, tokens and idempotency keys.
 * - Documents get ids `doc-1`, `doc-2`, ...; `getIndexingProgress` advances one step per call.
 * - Tenant isolation: when `ctx.token` is a JWT, its `tenant` claim (decoded, NOT verified) owns the
 *   documents it creates; another tenant gets `BackendError(404)` for them, as the real backend should.
 */
export class FakeBackend implements BackendClient {
  readonly calls: RecordedCall[] = [];
  cancelledStreams = 0;
  private readonly tokens: readonly string[];
  private readonly tokenDelayMs: number;
  private readonly indexingPolls: number;
  private nextDoc = 1;
  private readonly polls = new Map<string, number>();
  private readonly docTenants = new Map<string, string | undefined>();

  constructor(options: FakeBackendOptions = {}) {
    this.tokens = options.tokens ?? ["Hello", " ", "world"];
    this.tokenDelayMs = options.tokenDelayMs ?? 0;
    this.indexingPolls = options.indexingPolls ?? 3;
  }

  streamChat(request: ChatRequest, ctx: BackendCallContext): Promise<Response> {
    this.calls.push({ method: "streamChat", ctx, arg: request });
    if (ctx.signal?.aborted) return Promise.reject(ctx.signal.reason);
    if (!ctx.token) return Promise.resolve(new Response("unauthorized", { status: 401 }));
    const encoder = new TextEncoder();
    const frames = [
      ...this.tokens.map((text) => `event: token\ndata: ${JSON.stringify({ text })}\n\n`),
      "event: done\ndata: {}\n\n",
    ];
    let index = 0;
    let cancelled = false;
    let finished = false;
    const markCancelled = (): void => {
      if (!cancelled && !finished) {
        cancelled = true;
        this.cancelledStreams += 1;
      }
    };
    const body = new ReadableStream<Uint8Array>({
      start: (controller) => {
        ctx.signal?.addEventListener("abort", () => {
          markCancelled();
          try {
            controller.error(ctx.signal?.reason);
          } catch {
            // already closed or errored
          }
        });
      },
      pull: async (controller) => {
        if (this.tokenDelayMs > 0) await new Promise((r) => setTimeout(r, this.tokenDelayMs));
        const frame = frames[index];
        if (cancelled) return;
        if (frame === undefined) {
          finished = true;
          controller.close();
          return;
        }
        index += 1;
        controller.enqueue(encoder.encode(frame));
        if (index === frames.length) {
          // The `done` frame is out: a reader that stops here has not cancelled anything.
          finished = true;
          controller.close();
        }
      },
      cancel: markCancelled,
    });
    return Promise.resolve(
      new Response(body, { status: 200, headers: { "content-type": "text/event-stream" } }),
    );
  }

  createUpload(request: UploadRequest, ctx: BackendCallContext): Promise<UploadTicket> {
    this.calls.push({ method: "createUpload", ctx, arg: request });
    const denied = this.reject(ctx);
    if (denied) return Promise.reject(denied);
    const documentId = `doc-${this.nextDoc++}`;
    this.docTenants.set(documentId, tenantOf(ctx.token));
    return Promise.resolve({
      document_id: documentId,
      url: `http://storage.test/${documentId}?signature=fake`,
      headers: { "content-type": request.content_type },
      expires_at: "2030-01-01T00:00:00Z",
    });
  }

  startIndexing(documentId: string, ctx: BackendCallContext): Promise<void> {
    this.calls.push({ method: "startIndexing", ctx, arg: documentId });
    const denied = this.reject(ctx, documentId);
    if (denied) return Promise.reject(denied);
    this.polls.set(documentId, 0);
    return Promise.resolve();
  }

  getIndexingProgress(documentId: string, ctx: BackendCallContext): Promise<IndexingProgress> {
    this.calls.push({ method: "getIndexingProgress", ctx, arg: documentId });
    const denied = this.reject(ctx, documentId);
    if (denied) return Promise.reject(denied);
    const polls = this.polls.get(documentId);
    if (polls === undefined) return Promise.reject(new BackendError(404, "indexing not started"));
    this.polls.set(documentId, polls + 1);
    const processed = Math.min(polls, this.indexingPolls);
    const status = processed >= this.indexingPolls ? "done" : processed === 0 ? "queued" : "indexing";
    return Promise.resolve({
      document_id: documentId,
      status,
      processed,
      total: this.indexingPolls,
    });
  }

  /** The error a JSON call fails with, or `undefined` when it may proceed. */
  private reject(ctx: BackendCallContext, documentId?: string): unknown {
    if (ctx.signal?.aborted) return ctx.signal.reason;
    if (!ctx.token) return new BackendError(401, "missing service token");
    if (documentId === undefined) return undefined;
    if (!this.docTenants.has(documentId)) return new BackendError(404, "unknown document");
    const owner = this.docTenants.get(documentId);
    if (owner !== undefined && owner !== tenantOf(ctx.token)) {
      return new BackendError(404, "unknown document");
    }
    return undefined;
  }
}

/** The `tenant` claim of a JWT without verifying it (the fake trusts the BFF); `undefined` if absent. */
function tenantOf(token: string): string | undefined {
  try {
    const tenant = decodeJwt(token)["tenant"];
    return typeof tenant === "string" ? tenant : undefined;
  } catch {
    return undefined;
  }
}
