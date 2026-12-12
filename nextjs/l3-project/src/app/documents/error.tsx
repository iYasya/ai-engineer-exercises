"use client";

/**
 * Next.js 16 error boundary props: `error` is `unknown` (narrow with `instanceof Error` before reading
 * `message` / `digest`); `retry()` re-fetches and re-renders the segment (`reset()` only clears state).
 */
export default function DocumentsError(_props: { error: unknown; retry: () => void }): never {
  throw new Error("not implemented");
}
