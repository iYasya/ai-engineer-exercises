import { describe, it } from "vitest";

describe("proxySseResponse", () => {
  it.skip("sets the headers that disable buffering and compression", () => {});
  it.skip("delivers each frame as the upstream produces it (does not wait for the stream to end)", () => {});
  it.skip("passes a non-2xx upstream through with its status and body", () => {});
  it.skip("cancels the upstream body when the downstream is cancelled", () => {});
});

describe("parseSse", () => {
  it.skip("parses event and data fields", () => {});
  it.skip("handles a frame split across chunks, including a split UTF-8 character", () => {});
  it.skip("accepts CRLF line endings and joins multi-line data", () => {});
  it.skip("ignores comments and drops an incomplete trailing frame", () => {});
});
