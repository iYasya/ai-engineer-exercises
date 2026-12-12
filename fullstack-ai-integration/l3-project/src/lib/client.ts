import type { IndexingProgress, UploadTicket } from "./models.js";

/** Browser side of the chat: yields the text of each `token` event, in order. */
export interface ChatStreamOptions {
  fetchImpl?: typeof fetch;
  /** Aborting it aborts the `fetch` and ends the iteration without an error. */
  signal?: AbortSignal;
  /** Sent as `Idempotency-Key`. */
  idempotencyKey?: string;
  /** Sent as `traceparent`. */
  traceparent?: string;
}

/**
 * Calls `POST /api/chat` and yields token texts as they arrive.
 *
 * - Non-2xx: throws an `Error` that carries the status.
 * - Stops at the `done` event; an `error` event throws.
 * - An abort via `options.signal` ends the generator quietly (no throw) and cancels the response body.
 */
export function streamChat(
  _message: string,
  _options?: ChatStreamOptions,
): AsyncGenerator<string, void, void> {
  throw new Error("not implemented");
}

/** Does the actual HTTP PUT to the presigned URL; faked in tests, XHR-based in the browser (fetch has no upload progress). */
export interface UploadTransport {
  put(
    ticket: UploadTicket,
    body: Blob,
    onProgress: (loadedBytes: number, totalBytes: number) => void,
    signal?: AbortSignal,
  ): Promise<void>;
}

/**
 * Uploads `file` straight to storage using the ticket, reporting byte progress.
 *
 * - Rejects when the transport rejects; does not retry (an expired ticket needs a new ticket).
 * - Progress callbacks never exceed 100% and the final one reports all bytes.
 */
export function uploadToStorage(
  _ticket: UploadTicket,
  _file: Blob,
  _transport: UploadTransport,
  _onProgress: (fraction: number) => void,
  _signal?: AbortSignal,
): Promise<void> {
  throw new Error("not implemented");
}

export interface WatchIndexingOptions {
  intervalMs: number;
  signal?: AbortSignal;
  /** Injected so tests do not wait in real time. */
  sleep?: (ms: number) => Promise<void>;
}

/**
 * Polls `fetchProgress` until the document is `done` or `failed`, calling `onUpdate` for every new
 * snapshot, and resolves with the last one. Stops without error when `signal` aborts (resolves `null`).
 */
export function watchIndexing(
  _fetchProgress: () => Promise<IndexingProgress>,
  _onUpdate: (progress: IndexingProgress) => void,
  _options: WatchIndexingOptions,
): Promise<IndexingProgress | null> {
  throw new Error("not implemented");
}
