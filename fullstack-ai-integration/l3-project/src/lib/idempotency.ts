export type BeginResult =
  /** First time this key is seen: the caller owns the operation. */
  | { state: "started" }
  /** The same key finished before: replay `response`. */
  | { state: "replay"; response: StoredResponse }
  /** The same key is still running. */
  | { state: "in_progress" }
  /** The same key arrived with a different request fingerprint. */
  | { state: "conflict" };

export interface StoredResponse {
  status: number;
  body: string;
  headers: Record<string, string>;
}

/** Remembers the outcome of requests by `Idempotency-Key`. A Redis-backed version would implement the same interface. */
export interface IdempotencyStore {
  begin(key: string, fingerprint: string): Promise<BeginResult>;
  complete(key: string, response: StoredResponse): Promise<void>;
  /** Forget a started key, e.g. after a failure that should be retryable. */
  abandon(key: string): Promise<void>;
}

/** Single-process store with entries expiring after `ttlMs`; `now` is injectable for tests. */
export class InMemoryIdempotencyStore implements IdempotencyStore {
  constructor(
    readonly ttlMs: number,
    readonly now: () => number = Date.now,
  ) {}

  begin(_key: string, _fingerprint: string): Promise<BeginResult> {
    throw new Error("not implemented");
  }

  complete(_key: string, _response: StoredResponse): Promise<void> {
    throw new Error("not implemented");
  }

  abandon(_key: string): Promise<void> {
    throw new Error("not implemented");
  }
}

/**
 * Runs `operation` at most once per `(key, fingerprint)`.
 *
 * - `started`: run it, store its response with `complete`, return it. If it throws, `abandon` the key and rethrow.
 * - `replay`: return the stored response without running it.
 * - `in_progress`: return 409. `conflict`: return 422.
 */
export function runIdempotent(
  _store: IdempotencyStore,
  _key: string,
  _fingerprint: string,
  _operation: () => Promise<StoredResponse>,
): Promise<StoredResponse> {
  throw new Error("not implemented");
}
