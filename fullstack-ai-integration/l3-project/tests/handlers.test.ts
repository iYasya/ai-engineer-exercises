import { describe, it } from "vitest";

describe("handleChat", () => {
  it.skip("returns 401 without a session and makes no backend call", () => {});
  it.skip("returns 400 for an invalid body", () => {});
  it.skip("sends the backend a token whose tenant is the session's tenant", () => {});
  it.skip("streams the backend's tokens to the caller gradually", () => {});
  it.skip("ignores a tenant id in the request body: the token always carries the session tenant", () => {});
  it.skip("forwards the incoming traceparent with the same trace id and a new span id", () => {});
  it.skip("starts a new trace when the request has no traceparent", () => {});
});

describe("cancellation", () => {
  it.skip("aborting the request signal aborts the backend call", () => {});
  it.skip("the backend counts the stream as cancelled after the client disconnects", () => {});
});

describe("idempotency of chat", () => {
  it.skip("a repeated request with the same Idempotency-Key makes one backend call", () => {});
  it.skip("the same key with a different body is rejected with 422", () => {});
  it.skip("a request while the first is still running returns 409", () => {});
});

describe("upload handlers", () => {
  it.skip("handleCreateUpload returns a ticket and requires a session", () => {});
  it.skip("handleStartIndexing returns 202 and calls the backend once", () => {});
  it.skip("handleIndexingProgress proxies progress for a started document", () => {});
  it.skip("upload endpoints send the service token and traceparent", () => {});
  it.skip("another tenant gets 404 for a document it does not own (BackendError status passed through)", () => {});
});
