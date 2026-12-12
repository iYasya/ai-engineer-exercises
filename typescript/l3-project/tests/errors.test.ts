import { describe, it } from "vitest";

describe("errors", () => {
  it.skip("describeError covers every ClientError kind (exhaustive switch compiles with a never check)", () => {});
  it.skip("isRetryable is true for 429, 5xx, timeout and network", () => {});
  it.skip("isRetryable is false for aborted, validation, stream and other 4xx", () => {});
});
