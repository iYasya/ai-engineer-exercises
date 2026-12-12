import type { TraceContext } from "./models.js";

/** A fresh root context: random 16-byte trace id and 8-byte span id, `sampled: true`. `random` is injectable for tests. */
export function newTraceContext(
  _random?: (bytes: number) => Uint8Array,
): TraceContext {
  throw new Error("not implemented");
}

/**
 * Parses a W3C `traceparent` (`00-<traceId>-<spanId>-<flags>`).
 * Returns `null` for anything invalid (wrong version/length/hex, all-zero ids) instead of throwing.
 */
export function parseTraceparent(_header: string | null | undefined): TraceContext | null {
  throw new Error("not implemented");
}

/** Inverse of `parseTraceparent`; flags `01` when sampled, else `00`. */
export function formatTraceparent(_ctx: TraceContext): string {
  throw new Error("not implemented");
}

/**
 * The context to use inside this service for an incoming request: same `traceId` as `incoming` (or a new
 * root when it is null) with a fresh `spanId`.
 */
export function continueTrace(
  _incoming: TraceContext | null,
  _random?: (bytes: number) => Uint8Array,
): TraceContext {
  throw new Error("not implemented");
}
