import { describe, it } from "vitest";
import { makeClient } from "./helpers.js";
void makeClient;

describe("KnowledgeAssistantClient.streamAnswer", () => {
  it.skip("yields text-delta, citation and finish events in order", () => {});
  it.skip("reassembles events when the body is cut into 3-character chunks", () => {});
  it.skip("stops after the finish event", () => {});
  it.skip("throws ClientException(kind stream) on an error event", () => {});
  it.skip("throws ClientException(kind validation) on an event that fails the schema", () => {});
  it.skip("aborting the signal mid-stream ends the iterator with aborted and cancels the body", () => {});
  it.skip("breaking out of for-await cancels the underlying request", () => {});
  it.skip("retries a 503 before the first event but not after an event was yielded", () => {});
  it.skip("a consumer switch over event.type with a never check compiles for every event", () => {});
});
