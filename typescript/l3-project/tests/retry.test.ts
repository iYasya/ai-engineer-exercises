import { describe, it } from "vitest";

describe("retry with backoff", () => {
  it.skip("backoffDelayMs grows exponentially and is capped at maxDelayMs", () => {});
  it.skip("backoffDelayMs applies jitter from the injected random", () => {});
  it.skip("backoffDelayMs honours a larger retryAfterMs from the server", () => {});
  it.skip("withRetry returns the first success without sleeping", () => {});
  it.skip("withRetry retries 429 then succeeds, sleeping the computed delays", () => {});
  it.skip("withRetry stops after maxAttempts and returns the last error", () => {});
  it.skip("withRetry does not retry validation or 4xx errors", () => {});
  it.skip("aborting the signal during a backoff sleep returns aborted immediately", () => {});
});
