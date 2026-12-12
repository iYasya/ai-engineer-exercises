import type { SseEvent } from "./models.js";

/**
 * Headers an SSE response needs to reach the browser unbuffered through nginx and Next.js.
 * Fixed set: `content-type: text/event-stream`, `cache-control: no-cache, no-transform` (no-transform
 * stops proxies compressing the stream), `x-accel-buffering: no` (nginx), `connection: keep-alive`.
 */
export const SSE_HEADERS: Readonly<Record<string, string>> = {
  "content-type": "text/event-stream",
  "cache-control": "no-cache, no-transform",
  "x-accel-buffering": "no",
  connection: "keep-alive",
};

/**
 * Wraps the backend's SSE `Response` for the browser.
 *
 * - Body is the upstream stream, passed through without reading it into memory or reframing it.
 * - Status 2xx: replace headers with `SSE_HEADERS`. Non-2xx: return the status and body as they are.
 * - If the browser cancels the returned stream, the upstream body must be cancelled too.
 */
export function proxySseResponse(_upstream: Response): Response {
  throw new Error("not implemented");
}

/**
 * Parses an SSE byte stream into events, in arrival order.
 *
 * - Frames end with a blank line; `\n` and `\r\n` both work; chunks may split a frame or a UTF-8 character.
 * - Lines starting with `:` (comments) and unknown fields are ignored; a frame with no `data:` yields nothing.
 * - Stops when the stream ends; a trailing incomplete frame is dropped.
 * - Cancelling the iteration (`return()`) cancels the underlying reader.
 */
export function parseSse(_stream: ReadableStream<Uint8Array>): AsyncIterable<SseEvent> {
  throw new Error("not implemented");
}
