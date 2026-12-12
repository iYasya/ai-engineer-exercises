import { describe, it } from "vitest";

describe("trace context", () => {
  it.skip("newTraceContext produces 32 and 16 lowercase hex characters", () => {});
  it.skip("formatTraceparent and parseTraceparent round-trip", () => {});
  it.skip("parseTraceparent returns null for malformed or all-zero headers", () => {});
  it.skip("continueTrace keeps the trace id and changes the span id", () => {});
  it.skip("continueTrace starts a new root for a null incoming context", () => {});
});

describe("one trace across services", () => {
  it.skip("the backend call carries the same trace id the browser sent", () => {});
});
