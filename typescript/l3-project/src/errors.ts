/**
 * Every failure the client can produce, as a discriminated union on `kind`.
 * Callers `switch (error.kind)` and a `never` check in `default` makes a new kind a compile error.
 */
export type ClientError =
  | { kind: "http"; status: number; detail: string; retryAfterMs?: number }
  | { kind: "timeout"; afterMs: number }
  | { kind: "aborted" }
  | { kind: "network"; message: string }
  | { kind: "validation"; issues: string[] }
  | { kind: "stream"; message: string };

/** Result of a call: no exceptions for expected failures. */
export type Result<T> = { ok: true; value: T } | { ok: false; error: ClientError };

/** Exception wrapper, used where an async iterator must throw (see `streamAnswer`). */
export class ClientException extends Error {
  constructor(readonly error: ClientError) {
    super(describeError(error));
    this.name = "ClientException";
  }
}

/**
 * One-line, human-readable description of an error.
 * Must be an exhaustive `switch` with `const _exhaustive: never = error` in `default`.
 */
export function describeError(error: ClientError): string {
  void error;
  throw new Error("not implemented");
}

/**
 * Whether a failed attempt is worth retrying: 429 and 5xx `http`, `timeout` and `network` are;
 * `aborted`, `validation`, other 4xx and `stream` are not.
 */
export function isRetryable(error: ClientError): boolean {
  void error;
  throw new Error("not implemented");
}
