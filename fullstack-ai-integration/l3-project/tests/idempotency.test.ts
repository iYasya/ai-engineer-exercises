import { describe, it } from "vitest";

describe("InMemoryIdempotencyStore", () => {
  it.skip("begin returns started for a new key", () => {});
  it.skip("begin returns in_progress while the first call has not completed", () => {});
  it.skip("begin returns replay with the stored response after complete", () => {});
  it.skip("begin returns conflict for the same key with another fingerprint", () => {});
  it.skip("abandon makes the key usable again", () => {});
  it.skip("entries expire after the ttl", () => {});
});

describe("runIdempotent", () => {
  it.skip("runs the operation once for two sequential calls", () => {});
  it.skip("runs the operation once for two concurrent calls (the second gets 409)", () => {});
  it.skip("abandons the key and rethrows when the operation throws", () => {});
});
