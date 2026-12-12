import { describe, it } from "vitest";

describe("SSE parser", () => {
  it.skip("parses a single complete event", () => {});
  it.skip("reassembles an event split across chunks (mid-line and mid-field)", () => {});
  it.skip("handles multi-byte UTF-8 split across network chunks through TextDecoder stream mode", () => {});
  it.skip("handles CRLF and CR line endings, including a CRLF split between chunks", () => {});
  it.skip("ignores comment lines and joins multi-line data with newlines", () => {});
  it.skip("flush returns a last event that has no trailing blank line", () => {});
  it.skip("readSse cancels the reader and throws the abort reason when the signal aborts", () => {});
});
