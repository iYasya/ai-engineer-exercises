import { describe, it } from "vitest";
import { makeClient, validAnswer } from "./helpers.js";
void makeClient; void validAnswer;

describe("KnowledgeAssistantClient.ask", () => {
  it.skip("returns the validated answer on 200", () => {});
  it.skip("sends question and top_k as JSON to /v1/ask", () => {});
  it.skip("maps a 429 with Retry-After to an http error after retries are exhausted", () => {});
  it.skip("retries a 503 then succeeds", () => {});
  it.skip("returns a validation error (not an exception) for an invalid payload and does not retry it", () => {});
  it.skip("returns timeout when the backend hangs longer than timeoutMs", () => {});
  it.skip("returns aborted when the caller aborts the signal", () => {});
  it.skip("returns network when fetch rejects, after retries", () => {});
  it.skip("runs 20 queries with at most 3 in flight (helper or test harness), collecting failures with Promise.allSettled", () => {});
});
