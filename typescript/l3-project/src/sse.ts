/**
 * Incremental Server-Sent Events parser.
 *
 * Network chunks do not respect event boundaries: an event (`data: ...\n\n`) can be split anywhere,
 * even in the middle of a UTF-8 character or between `\r` and `\n`.
 */
export interface SseMessage {
  /** Value of the `event:` field, if any. */
  event?: string;
  /** All `data:` lines of the event joined with `\n`. */
  data: string;
}

export class SseParser {
  /**
   * Feeds a decoded text chunk (use one `TextDecoder` with `{ stream: true }` per response).
   * @returns the events completed by this chunk, in order; an incomplete tail is buffered.
   * Handles `\n`, `\r\n` and `\r` line endings, `:` comment lines, a missing space after `data:`
   * and multi-line `data`.
   */
  push(chunk: string): SseMessage[] {
    void chunk;
    throw new Error("not implemented");
  }

  /** Call when the stream ends: returns a final event that lacked its blank line, if any. */
  flush(): SseMessage[] {
    throw new Error("not implemented");
  }
}

/**
 * Turns a response body into SSE messages.
 * Stops reading (cancels the reader) when `signal` aborts; then throws the signal's reason.
 */
export function readSse(body: ReadableStream<Uint8Array>, signal?: AbortSignal): AsyncGenerator<SseMessage> {
  void body;
  void signal;
  throw new Error("not implemented");
}
