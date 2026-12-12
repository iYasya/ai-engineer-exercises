import type { ClientError, Result } from "./errors.js";

export interface RetryOptions {
  /** Total attempts including the first. */
  maxAttempts: number;
  baseDelayMs: number;
  maxDelayMs: number;
  /** Injectable for tests; defaults to a real, abortable timer. */
  sleep?: (ms: number, signal?: AbortSignal) => Promise<void>;
  /** Injectable randomness (0..1) for jitter; defaults to `Math.random`. */
  random?: () => number;
}

/**
 * Delay before attempt `attempt + 1` (`attempt` is 1-based: the one that just failed).
 * Exponential backoff with jitter, capped at `maxDelayMs`; a server `retryAfterMs` wins when larger.
 */
export function backoffDelayMs(attempt: number, error: ClientError, options: RetryOptions): number {
  void attempt;
  void error;
  void options;
  throw new Error("not implemented");
}

/**
 * Runs `operation` until it succeeds, fails with a non-retryable error or attempts run out.
 * `operation` reports failures by returning `{ ok: false }` (it does not throw).
 * Aborting `signal` stops waiting and returns `{ kind: "aborted" }` at once.
 */
export function withRetry<T>(
  operation: (attempt: number) => Promise<Result<T>>,
  options: RetryOptions,
  signal?: AbortSignal,
): Promise<Result<T>> {
  void operation;
  void options;
  void signal;
  throw new Error("not implemented");
}
