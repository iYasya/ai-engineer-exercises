import type { Result } from "./errors.js";
import type { AskRequest, AskResponseWire, StreamEventWire } from "./schemas.js";
import type { RetryOptions } from "./retry.js";

export interface ClientOptions {
  baseUrl: string;
  /** Injected so tests can pass a fake; defaults to global `fetch`. */
  fetch?: typeof fetch;
  /** Per-attempt timeout for `ask`; for streams, time until the first event. */
  timeoutMs: number;
  retry: RetryOptions;
  headers?: Record<string, string>;
}

export interface CallOptions {
  signal?: AbortSignal;
}

export class KnowledgeAssistantClient {
  constructor(readonly options: ClientOptions) {}

  /**
   * POST /v1/ask. Validates the JSON body with `askResponseSchema` before returning it.
   * Errors (never thrown): non-2xx -> `http` (parse `detail` and `Retry-After`), timeout ->
   * `timeout`, caller abort -> `aborted`, fetch failure -> `network`, bad body -> `validation`.
   * Retryable errors go through `withRetry`; each attempt gets its own timeout, and the caller's
   * signal cancels everything.
   */
  ask(request: AskRequest, call?: CallOptions): Promise<Result<AskResponseWire>> {
    void request;
    void call;
    throw new Error("not implemented");
  }

  /**
   * POST /v1/ask/stream, exposed as an async iterator of validated events.
   * Ends after a `finish` event. An `error` event or a transport failure throws `ClientException`
   * with `kind: "stream"` / `"network"`; an invalid event throws `kind: "validation"`.
   * Aborting `call.signal` stops the request and the iterator ends by throwing `aborted`.
   * Breaking out of `for await` must also cancel the underlying request.
   * Retry applies only until the first event has been yielded.
   */
  streamAnswer(request: AskRequest, call?: CallOptions): AsyncGenerator<StreamEventWire> {
    void request;
    void call;
    throw new Error("not implemented");
  }
}
